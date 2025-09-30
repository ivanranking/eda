#!/usr/bin/env python3
"""
Image Collection Creator for Medicinal Plants
Creates a visual collection of all leaf images and saves to file.
"""

import os
import cv2
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from pathlib import Path
import pandas as pd
from math import ceil
import warnings
warnings.filterwarnings('ignore')

def create_medicinal_plants_collection():
    """Create a visual collection of all medicinal plant leaf images."""

    # Check if required files exist
    if not os.path.exists('train.csv'):
        print("Error: train.csv not found. Please run create_train_csv.py first.")
        return

    if not os.path.exists('Segmented Medicinal Leaf Images'):
        print("Error: 'Segmented Medicinal Leaf Images' directory not found.")
        return

    # Load CSV data
    df = pd.read_csv('train.csv')
    print(f"Loaded {len(df)} image entries from CSV")

    # Group images by plant type
    plant_groups = {}
    loaded_images = 0

    for _, row in df.iterrows():
        # Handle Windows path separators
        img_filename = row['Image'].replace('\\', '/').split('/')[-1]
        img_path = os.path.join('Segmented Medicinal Leaf Images', img_filename)

        if os.path.exists(img_path):
            label = row['Label']
            if label not in plant_groups:
                plant_groups[label] = []
            plant_groups[label].append({
                'path': img_path,
                'filename': img_filename,
                'label': label
            })
            loaded_images += 1
        else:
            # Try alternative path format
            alt_path = row['Image']
            if os.path.exists(alt_path):
                label = row['Label']
                if label not in plant_groups:
                    plant_groups[label] = []
                plant_groups[label].append({
                    'path': alt_path,
                    'filename': os.path.basename(alt_path),
                    'label': label
                })
                loaded_images += 1

    print(f"Successfully loaded {loaded_images} images from {len(plant_groups)} plant types")

    # Create visual collection
    plant_types = list(plant_groups.keys())
    n_plants = len(plant_types)

    # Create grid layout (6 columns for better organization)
    cols = 6
    rows = ceil(n_plants / cols)

    # Create large figure for high-quality output
    fig = plt.figure(figsize=(25, 5 * rows))

    # Add title
    fig.suptitle('Complete Medicinal Plants Leaf Images Collection',
                fontsize=20, fontweight='bold', y=0.95)

    image_index = 1

    for plant_name in plant_types:
        images = plant_groups[plant_name]
        n_images = min(len(images), 3)  # Show up to 3 images per plant

        # Check if we have space for this plant (header + up to 3 images)
        if image_index > rows * cols - 3:  # Leave room for at least header + 3 images
            print(f"Warning: Not enough space for {plant_name}, stopping early")
            break

        # Plant header section
        plt.subplot(rows, cols, image_index)
        plt.text(0.5, 0.9, f"{plant_name}", ha='center', va='top',
                transform=plt.gca().transAxes, fontsize=14, fontweight='bold')
        plt.text(0.5, 0.6, f"Total Images: {len(images)}", ha='center', va='top',
                transform=plt.gca().transAxes, fontsize=10)
        plt.text(0.5, 0.3, f"Sample images shown:", ha='center', va='top',
                transform=plt.gca().transAxes, fontsize=10)
        plt.axis('off')

        image_index += 1

        # Display sample images for this plant
        for i in range(min(3, n_images)):
            if image_index > rows * cols:
                break

            plt.subplot(rows, cols, image_index)

            img_path = images[i]['path']
            try:
                img = mpimg.imread(img_path)
                plt.imshow(img)
                plt.title(f"Image {i+1}", fontsize=10, fontweight='bold', pad=5)
                plt.axis('off')
            except Exception as e:
                plt.text(0.5, 0.5, f"Error loading\n{images[i]['filename']}",
                       ha='center', va='center', transform=plt.gca().transAxes,
                       fontsize=8, wrap=True)
                plt.axis('off')

            image_index += 1

    plt.tight_layout()

    # Save to multiple formats
    output_file_png = 'medicinal_plants_collection.png'
    output_file_pdf = 'medicinal_plants_collection.pdf'

    try:
        plt.savefig(output_file_png, dpi=300, bbox_inches='tight')
        print(f"[SUCCESS] Image collection saved as: {output_file_png}")
    except Exception as e:
        print(f"[ERROR] Error saving PNG: {e}")

    try:
        plt.savefig(output_file_pdf, dpi=300, bbox_inches='tight')
        print(f"[SUCCESS] Image collection saved as: {output_file_pdf}")
    except Exception as e:
        print(f"[ERROR] Error saving PDF: {e}")

    # Don't call plt.show() as it may not work in all environments
    # Instead, just close the figure
    plt.close(fig)

    print("\nCollection Summary:")
    print(f"   • Total plant species: {len(plant_groups)}")
    print(f"   • Total images loaded: {loaded_images}")
    print(f"   • Grid layout: {rows} rows × {cols} columns")
    print(f"   • Images per plant: up to 3 samples shown")

    # Show some statistics
    print("\nPlant Statistics:")
    for plant, images in sorted(plant_groups.items()):
        print(f"   • {plant}: {len(images)} images")

if __name__ == "__main__":
    print("Creating Medicinal Plants Leaf Images Collection...")
    create_medicinal_plants_collection()