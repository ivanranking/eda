import os
import pandas as pd

# Define the base image directory
image_base_dir = "Segmented Medicinal Leaf Images"

# Initialize lists to store data
image_paths = []
labels = []

# Walk through all subdirectories
for root, dirs, files in os.walk(image_base_dir):
    for file in files:
        if file.lower().endswith(('.jpg', '.jpeg', '.png')):
            # Get the full path relative to the base directory
            full_path = os.path.join(root, file)

            # Extract the plant name from the directory path
            # The plant name is the last directory in the path
            path_parts = root.split(os.sep)
            plant_name = path_parts[-1]  # Last part is the plant species directory

            image_paths.append(full_path)
            labels.append(plant_name)

# Create DataFrame
df = pd.DataFrame({
    'Image': image_paths,
    'Label': labels
})

# Save to CSV
df.to_csv('train.csv', index=False)

print(f"Created train.csv with {len(df)} entries")
print(f"Number of unique classes: {df['Label'].nunique()}")
print("\nClass distribution:")
print(df['Label'].value_counts().head(10))