import pandas as pd
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.optimizers import Adam
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns
import os
from PIL import Image

# Set random seed for reproducibility
np.random.seed(42)
tf.random.set_seed(42)

# 1. Load and preprocess data
print("Loading dataset...")
df = pd.read_csv('train.csv')

# Encode labels
label_encoder = LabelEncoder()
df['Encoded_Label'] = label_encoder.fit_transform(df['Label'])

# Split data into train and validation sets
train_df, val_df = train_test_split(df, test_size=0.2, stratify=df['Encoded_Label'], random_state=42)

print(f"Training samples: {len(train_df)}")
print(f"Validation samples: {len(val_df)}")
print(f"Number of classes: {len(label_encoder.classes_)}")

# 2. Create data generators
BATCH_SIZE = 32
IMG_SIZE = (224, 224)

train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=20,
    width_shift_range=0.2,
    height_shift_range=0.2,
    shear_range=0.2,
    zoom_range=0.2,
    horizontal_flip=True,
    fill_mode='nearest'
)

val_datagen = ImageDataGenerator(rescale=1./255)

# Custom generator function
def create_generator(dataframe, datagen, shuffle=True):
    while True:
        if shuffle:
            dataframe = dataframe.sample(frac=1).reset_index(drop=True)

        for start in range(0, len(dataframe), BATCH_SIZE):
            end = min(start + BATCH_SIZE, len(dataframe))
            batch_df = dataframe.iloc[start:end]

            images = []
            labels = []

            for _, row in batch_df.iterrows():
                try:
                    img = Image.open(row['Image'])
                    img = img.resize(IMG_SIZE)
                    img = img.convert('RGB')  # Ensure RGB format
                    img_array = np.array(img)
                    images.append(img_array)
                    labels.append(row['Encoded_Label'])
                except Exception as e:
                    print(f"Error loading image {row['Image']}: {e}")
                    continue

            if images:
                images = np.array(images)
                labels = np.array(labels)
                yield images, labels

# Create generators
train_generator = create_generator(train_df, train_datagen, shuffle=True)
val_generator = create_generator(val_df, val_datagen, shuffle=False)

# 3. Build the model using transfer learning
print("Building model...")
base_model = MobileNetV2(weights='imagenet', include_top=False, input_shape=(224, 224, 3))

# Freeze base model layers
for layer in base_model.layers:
    layer.trainable = False

# Add custom layers
model = models.Sequential([
    base_model,
    layers.GlobalAveragePooling2D(),
    layers.Dense(512, activation='relu'),
    layers.BatchNormalization(),
    layers.Dropout(0.5),
    layers.Dense(256, activation='relu'),
    layers.BatchNormalization(),
    layers.Dropout(0.3),
    layers.Dense(len(label_encoder.classes_), activation='softmax')
])

# Compile model
model.compile(
    optimizer=Adam(learning_rate=0.001),
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

model.summary()

# 4. Training callbacks
callbacks = [
    tf.keras.callbacks.EarlyStopping(
        monitor='val_accuracy',
        patience=10,
        restore_best_weights=True,
        verbose=1
    ),
    tf.keras.callbacks.ReduceLROnPlateau(
        monitor='val_loss',
        factor=0.2,
        patience=5,
        min_lr=1e-6,
        verbose=1
    ),
    tf.keras.callbacks.ModelCheckpoint(
        'best_medicinal_plant_model.h5',
        monitor='val_accuracy',
        save_best_only=True,
        verbose=1
    )
]

# 5. Train the model
print("Starting training...")
EPOCHS = 50
STEPS_PER_EPOCH = len(train_df) // BATCH_SIZE
VALIDATION_STEPS = len(val_df) // BATCH_SIZE

history = model.fit(
    train_generator,
    steps_per_epoch=STEPS_PER_EPOCH,
    epochs=EPOCHS,
    validation_data=val_generator,
    validation_steps=VALIDATION_STEPS,
    callbacks=callbacks,
    verbose=1
)

# 6. Save the final model and label encoder
model.save('medicinal_plant_model_final.h5')
np.save('label_encoder_classes.npy', label_encoder.classes_)

print("Model and label encoder saved!")

# 7. Plot training history
plt.figure(figsize=(12, 4))

plt.subplot(1, 2, 1)
plt.plot(history.history['accuracy'], label='Training Accuracy')
plt.plot(history.history['val_accuracy'], label='Validation Accuracy')
plt.title('Model Accuracy')
plt.xlabel('Epoch')
plt.ylabel('Accuracy')
plt.legend()

plt.subplot(1, 2, 2)
plt.plot(history.history['loss'], label='Training Loss')
plt.plot(history.history['val_loss'], label='Validation Loss')
plt.title('Model Loss')
plt.xlabel('Epoch')
plt.ylabel('Loss')
plt.legend()

plt.tight_layout()
plt.savefig('training_history.png', dpi=300, bbox_inches='tight')
plt.show()

# 8. Evaluate on validation set
print("\nEvaluating model on validation set...")
val_predictions = []
val_true_labels = []

for i in range(len(val_df)):
    try:
        img = Image.open(val_df.iloc[i]['Image'])
        img = img.resize(IMG_SIZE)
        img = img.convert('RGB')
        img_array = np.array(img) / 255.0
        img_array = np.expand_dims(img_array, axis=0)

        pred = model.predict(img_array, verbose=0)
        val_predictions.append(np.argmax(pred))
        val_true_labels.append(val_df.iloc[i]['Encoded_Label'])
    except Exception as e:
        print(f"Error processing validation image {val_df.iloc[i]['Image']}: {e}")
        continue

# 9. Print classification report
print("\nClassification Report:")
print(classification_report(
    val_true_labels,
    val_predictions,
    target_names=label_encoder.classes_,
    zero_division=0
))

# 10. Create confusion matrix
cm = confusion_matrix(val_true_labels, val_predictions)
plt.figure(figsize=(20, 20))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
            xticklabels=label_encoder.classes_,
            yticklabels=label_encoder.classes_)
plt.title('Confusion Matrix')
plt.xlabel('Predicted Label')
plt.ylabel('True Label')
plt.xticks(rotation=90)
plt.yticks(rotation=0)
plt.tight_layout()
plt.savefig('confusion_matrix.png', dpi=300, bbox_inches='tight')
plt.show()

print("\nTraining completed successfully!")
print(f"Best validation accuracy: {max(history.history['val_accuracy']):.4f}")
print(f"Final training accuracy: {history.history['accuracy'][-1]:.4f}")
print(f"Final validation accuracy: {history.history['val_accuracy'][-1]:.4f}")