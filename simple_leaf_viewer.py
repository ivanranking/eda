#!/usr/bin/env python3
"""
Simple Leaf Image Viewer for Medicinal Plants
Displays all leaf images in a grid format with names and basic details.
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

class SimpleLeafViewer:
    def __init__(self, image_dir='Segmented Medicinal Leaf Images', csv_path='train.csv'):
        """
        Initialize the simple leaf viewer.

        Args:
            image_dir (str): Directory containing the images
            csv_path (str): Path to the CSV file with labels
        """
        self.image_dir = image_dir
        self.csv_path = csv_path
        self.images_data = []

        # Load and organize data
        self.load_data()

    def load_data(self):
        """Load image data and organize by plant type."""
        try:
            # Load CSV data
            df = pd.read_csv(self.csv_path)
            print(f"Loaded CSV with {len(df)} rows")

            # Group images by label
            plant_groups = {}
            for i, row in df.iterrows():
                # Handle both Windows and Unix path separators
                img_filename = row['Image'].replace('\\', '/').split('/')[-1]
                img_path = os.path.join(self.image_dir, img_filename)

                # Also try the original path format from CSV
                if not os.path.exists(img_path):
                    img_path = row['Image']

                if os.path.exists(img_path):
                    label = row['Label']
                    if label not in plant_groups:
                        plant_groups[label] = []
                    plant_groups[label].append({
                        'path': img_path,
                        'filename': img_filename,
                        'label': label
                    })
                else:
                    print(f"Warning: Image not found: {img_path}")

            self.images_data = plant_groups
            total_images = sum(len(images) for images in plant_groups.values())
            print(f"Successfully loaded {total_images} images from {len(plant_groups)} plant types")

            # Show sample of what was loaded
            for plant, images in list(plant_groups.items())[:3]:
                print(f"  {plant}: {len(images)} images")

        except Exception as e:
            print(f"Error loading data: {e}")
            import traceback
            traceback.print_exc()

    def display_all_leaves(self, max_images_per_plant=5, save_to_file=True):
        """Display all leaf images in a grid format and optionally save to file."""
        if not self.images_data:
            print("No images to display")
            return

        # Calculate grid layout - show up to 6 plants per row
        plant_types = list(self.images_data.keys())
        n_plants = len(plant_types)

        # Create a grid layout (6 columns for better overview)
        cols = min(6, n_plants)
        rows = ceil(n_plants / cols)

        # Create figure with larger size for better visibility
        fig = plt.figure(figsize=(24, 4 * rows))

        image_index = 1

        for plant_name in plant_types:
            images = self.images_data[plant_name]
            n_images = min(len(images), max_images_per_plant)

            # Add plant title section
            plt.subplot(rows, cols, image_index)
            plt.text(0.5, 0.9, f"{plant_name}", ha='center', va='top',
                    transform=plt.gca().transAxes, fontsize=12, fontweight='bold')
            plt.text(0.5, 0.7, f"Total: {len(images)} images", ha='center', va='top',
                    transform=plt.gca().transAxes, fontsize=9)
            plt.text(0.5, 0.5, f"Sample images:", ha='center', va='top',
                    transform=plt.gca().transAxes, fontsize=9)
            plt.axis('off')

            image_index += 1

            # Display sample images for this plant
            for i in range(min(4, n_images)):  # Show up to 4 images per plant
                if image_index > rows * cols:
                    break

                plt.subplot(rows, cols, image_index)

                img_path = images[i]['path']
                try:
                    img = mpimg.imread(img_path)
                    plt.imshow(img)
                    plt.title(f"Img {i+1}", fontsize=8, fontweight='bold', pad=2)
                    plt.axis('off')
                except Exception as e:
                    plt.text(0.5, 0.5, f"Error loading\n{images[i]['filename']}",
                           ha='center', va='center', transform=plt.gca().transAxes,
                           fontsize=6, wrap=True)
                    plt.axis('off')

                image_index += 1

        plt.tight_layout()
        plt.suptitle('Medicinal Plants Leaf Images Collection',
                    fontsize=16, fontweight='bold', y=0.98)

        # Save to file if requested
        if save_to_file:
            output_file = 'medicinal_plants_collection.png'
            plt.savefig(output_file, dpi=300, bbox_inches='tight')
            print(f"\n✅ Images saved to: {output_file}")

        plt.show()

    def display_plant_details(self, plant_name=None):
        """Display detailed information for a specific plant or all plants."""
        if not self.images_data:
            print("No data to display")
            return

        if plant_name:
            if plant_name not in self.images_data:
                print(f"Plant '{plant_name}' not found")
                return
            plants_to_show = {plant_name: self.images_data[plant_name]}
        else:
            plants_to_show = self.images_data

        for plant, images in plants_to_show.items():
            print(f"\n{'='*60}")
            print(f"PLANT: {plant}")
            print(f"{'='*60}")
            print(f"Total Images: {len(images)}")

            # Show first few image filenames
            print("\nSample Images:")
            for i, img_data in enumerate(images[:8]):  # Show first 8 images
                print(f"  {i+1:2d}. {img_data['filename']}")

            if len(images) > 8:
                print(f"  ... and {len(images) - 8} more images")

            # Show image statistics
            print("\nImage Statistics:")
            file_sizes = []
            for img_data in images[:10]:  # Check first 10 images for size stats
                try:
                    file_sizes.append(os.path.getsize(img_data['path']))
                except:
                    pass

            if file_sizes:
                avg_size = sum(file_sizes) / len(file_sizes)
                print(f"  Average file size: {avg_size/1024:.1f} KB")
                print(f"  File size range: {min(file_sizes)/1024:.1f} - {max(file_sizes)/1024:.1f} KB")

    def create_summary_report(self):
        """Create a summary report of all plants and their images."""
        if not self.images_data:
            print("No data for report")
            return

        print(f"\n{'='*80}")
        print("MEDICINAL PLANTS LEAF IMAGES - SUMMARY REPORT")
        print(f"{'='*80}")

        total_images = 0
        for plant, images in self.images_data.items():
            print(f"\n{plant}:")
            print(f"  • Total images: {len(images)}")
            total_images += len(images)

            # Show image size distribution
            size_categories = {'Small (<50KB)': 0, 'Medium (50-200KB)': 0, 'Large (>200KB)': 0}
            for img_data in images:
                try:
                    size = os.path.getsize(img_data['path']) / 1024  # Size in KB
                    if size < 50:
                        size_categories['Small (<50KB)'] += 1
                    elif size <= 200:
                        size_categories['Medium (50-200KB)'] += 1
                    else:
                        size_categories['Large (>200KB)'] += 1
                except:
                    pass

            print("  • Size distribution:")
            for category, count in size_categories.items():
                if count > 0:
                    print(f"    - {category}: {count}")

        print(f"\n{'='*80}")
        print(f"GRAND TOTAL: {total_images} images from {len(self.images_data)} plant types")
        print(f"{'='*80}")

def main():
    """Main function to run the simple leaf viewer."""
    print("Starting Simple Medicinal Plants Leaf Viewer...")

    # Check if required files exist
    if not os.path.exists('train.csv'):
        print("Error: train.csv not found. Please run create_train_csv.py first.")
        return

    if not os.path.exists('Segmented Medicinal Leaf Images'):
        print("Error: 'Segmented Medicinal Leaf Images' directory not found.")
        return

    # Create and run the viewer
    viewer = SimpleLeafViewer()

    # Display summary report
    viewer.create_summary_report()

    # Display all images in grid format and save to file
    print("\nDisplaying all leaf images in grid format...")
    try:
        viewer.display_all_leaves(max_images_per_plant=4, save_to_file=True)
        print("✅ Successfully displayed all plant images!")
    except Exception as e:
        print(f"Error displaying images: {e}")
        print("Falling back to text-based display...")
        # Show text-based information instead
        viewer.display_plant_details()

if __name__ == "__main__":
    main()