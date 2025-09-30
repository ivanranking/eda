#!/usr/bin/env python3
"""
Comprehensive Exploratory Data Analysis (EDA) for Medicinal Plants Dataset
This script performs detailed analysis of the medicinal plant leaf images dataset.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from PIL import Image
import os
from pathlib import Path
import warnings
from collections import Counter
import cv2

# Set style for better plots
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")
warnings.filterwarnings('ignore')

# Configure matplotlib for better display
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10
plt.rcParams['axes.labelsize'] = 12
plt.rcParams['axes.titlesize'] = 14

class MedicinalPlantsEDA:
    def __init__(self, csv_path='train.csv', image_dir='Segmented Medicinal Leaf Images'):
        """
        Initialize EDA class with dataset paths.

        Args:
            csv_path (str): Path to the CSV file containing image paths and labels
            image_dir (str): Directory containing the images
        """
        self.csv_path = csv_path
        self.image_dir = image_dir
        self.df = None
        self.image_stats = []

    def load_data(self):
        """Load the dataset from CSV file."""
        print("Loading dataset...")
        self.df = pd.read_csv(self.csv_path)
        print(f"Dataset loaded with {len(self.df)} samples")
        print(f"Number of unique classes: {self.df['Label'].nunique()}")

        # Add full image paths
        self.df['Image_Path'] = self.df['Image'].apply(
            lambda x: os.path.join(self.image_dir, x)
        )

        return self.df

    def basic_statistics(self):
        """Generate basic dataset statistics."""
        print("\n" + "="*50)
        print("BASIC DATASET STATISTICS")
        print("="*50)

        print(f"Total number of images: {len(self.df)}")
        print(f"Number of unique classes: {self.df['Label'].nunique()}")

        # Check for missing values
        missing_values = self.df.isnull().sum()
        print(f"Missing values: {missing_values.sum()}")

        # Check for duplicate images
        duplicates = self.df.duplicated(subset=['Image']).sum()
        print(f"Duplicate image entries: {duplicates}")

        # Class distribution
        class_counts = self.df['Label'].value_counts()
        print(f"\nClass distribution (top 10):")
        print(class_counts.head(10))

        print(f"\nClass distribution (bottom 10):")
        print(class_counts.tail(10))

        return class_counts

    def analyze_class_distribution(self):
        """Analyze and visualize class distribution."""
        print("\n" + "="*50)
        print("CLASS DISTRIBUTION ANALYSIS")
        print("="*50)

        class_counts = self.df['Label'].value_counts()

        # Plot class distribution
        plt.figure(figsize=(15, 8))

        # Bar plot for all classes
        plt.subplot(1, 2, 1)
        class_counts.plot(kind='bar', color='skyblue')
        plt.title('Distribution of All Classes', fontsize=16)
        plt.xlabel('Plant Species')
        plt.ylabel('Number of Images')
        plt.xticks(rotation=90)

        # Pie chart for top 10 classes
        plt.subplot(1, 2, 2)
        top_10 = class_counts.head(10)
        plt.pie(top_10.values, labels=top_10.index, autopct='%1.1f%%', startangle=140)
        plt.title('Top 10 Plant Classes Distribution', fontsize=16)

        plt.tight_layout()
        plt.savefig('class_distribution.png', dpi=300, bbox_inches='tight')
        plt.show()

        # Identify imbalanced classes
        mean_count = class_counts.mean()
        std_count = class_counts.std()

        balanced_classes = class_counts[
            (class_counts >= mean_count - std_count) &
            (class_counts <= mean_count + std_count)
        ]

        imbalanced_classes = class_counts[
            (class_counts < mean_count - std_count) |
            (class_counts > mean_count + std_count)
        ]

        print(f"\nBalanced classes (within 1 std dev): {len(balanced_classes)}")
        print(f"Imbalanced classes: {len(imbalanced_classes)}")

        # Rare classes (less than 10 samples)
        rare_classes = class_counts[class_counts < 10]
        print(f"Classes with < 10 samples: {len(rare_classes)}")
        if len(rare_classes) > 0:
            print("Rare classes:")
            print(rare_classes)

        return class_counts, balanced_classes, imbalanced_classes, rare_classes

    def analyze_image_properties(self, sample_size=100):
        """Analyze image properties like dimensions, file sizes, etc."""
        print("\n" + "="*50)
        print("IMAGE PROPERTIES ANALYSIS")
        print("="*50)

        # Sample images for analysis
        sample_df = self.df.sample(min(sample_size, len(self.df)), random_state=42)

        widths, heights, file_sizes, aspect_ratios = [], [], [], []
        color_modes, channels = [], []

        print(f"Analyzing {len(sample_df)} images...")

        processed_count = 0
        for idx, row in sample_df.iterrows():
            try:
                img_path = row['Image_Path']

                if not os.path.exists(img_path):
                    print(f"Image not found: {img_path}")
                    continue

                # Get file size
                file_sizes.append(os.path.getsize(img_path))

                # Open image
                img = Image.open(img_path)
                width, height = img.size
                widths.append(width)
                heights.append(height)
                aspect_ratios.append(width / height)

                # Color mode
                color_modes.append(img.mode)

                # Channels
                if img.mode == 'RGB':
                    channels.append(3)
                elif img.mode == 'RGBA':
                    channels.append(4)
                elif img.mode == 'L':
                    channels.append(1)
                else:
                    channels.append(len(img.getbands()))

                processed_count += 1

            except Exception as e:
                print(f"Error processing {row['Image']}: {e}")
                continue

        print(f"Successfully processed {processed_count} images out of {len(sample_df)}")

        # Statistics
        if widths and heights and file_sizes:
            print("\nImage Dimensions:")
            print(f"Width - Mean: {np.mean(widths):.2f}, Std: {np.std(widths):.2f}, Min: {np.min(widths)}, Max: {np.max(widths)}")
            print(f"Height - Mean: {np.mean(heights):.2f}, Std: {np.std(heights):.2f}, Min: {np.min(heights)}, Max: {np.max(heights)}")

            print("\nFile Sizes:")
            print(f"Mean: {np.mean(file_sizes)/1024:.2f} KB, Min: {np.min(file_sizes)/1024:.2f} KB, Max: {np.max(file_sizes)/1024:.2f} KB")
        else:
            print("\nNo image data available for analysis")
            return None

        print("\nColor Modes:")
        color_mode_counts = Counter(color_modes)
        for mode, count in color_mode_counts.items():
            print(f"{mode}: {count} images")

        # Visualizations
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))

        # Width distribution
        axes[0, 0].hist(widths, bins=20, alpha=0.7, color='blue')
        axes[0, 0].set_title('Image Width Distribution')
        axes[0, 0].set_xlabel('Width (pixels)')
        axes[0, 0].set_ylabel('Frequency')

        # Height distribution
        axes[0, 1].hist(heights, bins=20, alpha=0.7, color='green')
        axes[0, 1].set_title('Image Height Distribution')
        axes[0, 1].set_xlabel('Height (pixels)')
        axes[0, 1].set_ylabel('Frequency')

        # Aspect ratio distribution
        axes[0, 2].hist(aspect_ratios, bins=20, alpha=0.7, color='red')
        axes[0, 2].set_title('Aspect Ratio Distribution')
        axes[0, 2].set_xlabel('Width/Height Ratio')
        axes[0, 2].set_ylabel('Frequency')

        # File size distribution
        axes[1, 0].hist(file_sizes, bins=20, alpha=0.7, color='purple')
        axes[1, 0].set_title('File Size Distribution')
        axes[1, 0].set_xlabel('File Size (bytes)')
        axes[1, 0].set_ylabel('Frequency')

        # Color mode distribution
        color_labels, color_counts = zip(*color_mode_counts.items())
        axes[1, 1].pie(color_counts, labels=color_labels, autopct='%1.1f%%', startangle=140)
        axes[1, 1].set_title('Color Mode Distribution')

        # Scatter plot of width vs height
        axes[1, 2].scatter(widths, heights, alpha=0.6)
        axes[1, 2].set_xlabel('Width (pixels)')
        axes[1, 2].set_ylabel('Height (pixels)')
        axes[1, 2].set_title('Width vs Height Scatter Plot')

        plt.tight_layout()
        plt.savefig('image_properties_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()

        return {
            'widths': widths,
            'heights': heights,
            'file_sizes': file_sizes,
            'aspect_ratios': aspect_ratios,
            'color_modes': color_modes,
            'channels': channels
        }

    def analyze_color_distributions(self, sample_size=50):
        """Analyze color distributions in images."""
        print("\n" + "="*50)
        print("COLOR DISTRIBUTION ANALYSIS")
        print("="*50)

        # Sample images for color analysis
        sample_df = self.df.sample(min(sample_size, len(self.df)), random_state=42)

        print(f"Analyzing color distributions for {len(sample_df)} images...")

        color_stats = []

        for idx, row in sample_df.iterrows():
            try:
                img_path = row['Image_Path']

                if not os.path.exists(img_path):
                    continue

                # Load image with OpenCV for better color analysis
                img = cv2.imread(img_path)
                if img is None:
                    continue

                img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

                # Calculate mean colors
                mean_colors = np.mean(img, axis=(0, 1))
                std_colors = np.std(img, axis=(0, 1))

                color_stats.append({
                    'label': row['Label'],
                    'mean_r': mean_colors[0],
                    'mean_g': mean_colors[1],
                    'mean_b': mean_colors[2],
                    'std_r': std_colors[0],
                    'std_g': std_colors[1],
                    'std_b': std_colors[2]
                })

            except Exception as e:
                print(f"Error processing {row['Image']}: {e}")
                continue

        if not color_stats:
            print("No images could be processed for color analysis")
            return None

        color_df = pd.DataFrame(color_stats)

        # Plot color distributions
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))

        # Mean colors by class
        top_classes = color_df['label'].value_counts().head(5).index

        for i, class_name in enumerate(top_classes):
            class_data = color_df[color_df['label'] == class_name]

            if len(class_data) > 0:
                row, col = i // 3, i % 3

                # Mean RGB values
                means = [class_data['mean_r'].mean(), class_data['mean_g'].mean(), class_data['mean_b'].mean()]
                stds = [class_data['std_r'].mean(), class_data['std_g'].mean(), class_data['std_b'].mean()]

                axes[row, col].bar(['R', 'G', 'B'], means, yerr=stds, capsize=5, alpha=0.7)
                axes[row, col].set_title(f'{class_name[:20]}...')
                axes[row, col].set_ylabel('Mean Intensity')

        plt.tight_layout()
        plt.savefig('color_distribution_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()

        # Overall color statistics
        print("\nOverall Color Statistics:")
        print(f"Mean R: {color_df['mean_r'].mean():.2f} ± {color_df['std_r'].mean():.2f}")
        print(f"Mean G: {color_df['mean_g'].mean():.2f} ± {color_df['std_g'].mean():.2f}")
        print(f"Mean B: {color_df['mean_b'].mean():.2f} ± {color_df['std_b'].mean():.2f}")

        return color_df

    def visualize_sample_images(self, samples_per_class=4, max_classes=6):
        """Visualize sample images from different classes."""
        print("\n" + "="*50)
        print("SAMPLE IMAGES VISUALIZATION")
        print("="*50)

        # Get top classes
        top_classes = self.df['Label'].value_counts().head(max_classes).index

        # Calculate grid size
        n_classes = len(top_classes)
        n_cols = min(4, samples_per_class)
        n_rows = (n_classes * samples_per_class + n_cols - 1) // n_cols

        fig, axes = plt.subplots(n_rows, n_cols, figsize=(20, 5 * n_rows))

        if n_rows == 1:
            axes = axes.reshape(1, -1)
        elif n_cols == 1:
            axes = axes.reshape(-1, 1)

        plot_idx = 0

        for class_name in top_classes:
            class_images = self.df[self.df['Label'] == class_name]

            # Sample images from this class
            sample_images = class_images.sample(
                min(samples_per_class, len(class_images)),
                random_state=42
            )

            for _, row in sample_images.iterrows():
                if plot_idx >= len(axes.flat):
                    break

                try:
                    img_path = row['Image_Path']

                    if os.path.exists(img_path):
                        img = Image.open(img_path)

                        axes.flat[plot_idx].imshow(img)
                        axes.flat[plot_idx].set_title(
                            f"{class_name[:25]}...",
                            fontsize=10,
                            pad=10
                        )
                        axes.flat[plot_idx].axis('off')

                        plot_idx += 1

                except Exception as e:
                    print(f"Error loading image {row['Image']}: {e}")
                    plot_idx += 1
                    continue

        # Hide empty subplots
        for i in range(plot_idx, len(axes.flat)):
            axes.flat[i].set_visible(False)

        plt.suptitle('Sample Images from Different Plant Classes', fontsize=16, y=0.98)
        plt.tight_layout()
        plt.savefig('sample_images_grid.png', dpi=300, bbox_inches='tight')
        plt.show()

    def generate_eda_report(self):
        """Generate a comprehensive EDA report."""
        print("\n" + "="*60)
        print("COMPREHENSIVE EDA REPORT")
        print("="*60)

        # Load data
        self.load_data()

        # Basic statistics
        class_counts = self.basic_statistics()

        # Class distribution analysis
        class_counts, balanced_classes, imbalanced_classes, rare_classes = self.analyze_class_distribution()

        # Image properties analysis
        image_props = self.analyze_image_properties(sample_size=200)

        # Color distribution analysis
        color_stats = self.analyze_color_distributions(sample_size=100)

        # Sample images visualization
        self.visualize_sample_images(samples_per_class=3, max_classes=8)

        # Generate summary report
        print("\n" + "="*60)
        print("SUMMARY REPORT")
        print("="*60)

        print(f"Dataset Size: {len(self.df)} images")
        print(f"Number of Classes: {self.df['Label'].nunique()}")
        print(f"Classes with most samples: {class_counts.index[0]} ({class_counts.iloc[0]} images)")
        print(f"Classes with least samples: {class_counts.index[-1]} ({class_counts.iloc[-1]} images)")

        if image_props:
            print(f"Average image dimensions: {np.mean(image_props['widths']):.0f} x {np.mean(image_props['heights']):.0f}")
            print(f"Average file size: {np.mean(image_props['file_sizes'])/1024:.0f} KB")

        print(f"Balanced classes: {len(balanced_classes)}")
        print(f"Imbalanced classes: {len(imbalanced_classes)}")
        print(f"Rare classes (< 10 samples): {len(rare_classes)}")

        # Recommendations
        print("\n" + "="*60)
        print("RECOMMENDATIONS")
        print("="*60)

        if len(rare_classes) > 0:
            print(f"⚠️  Consider data augmentation for {len(rare_classes)} rare classes")

        if len(imbalanced_classes) > len(balanced_classes):
            print("⚠️  Dataset shows significant class imbalance")

        if image_props and np.std(image_props['widths']) > 100:
            print("⚠️  High variation in image dimensions - consider standardization")

        print("✅ EDA completed successfully!")
        print("📊 All visualizations saved as PNG files")

def main():
    """Main function to run the EDA."""
    print("Starting Comprehensive EDA for Medicinal Plants Dataset...")

    # Initialize EDA class
    eda = MedicinalPlantsEDA()

    # Generate comprehensive report
    eda.generate_eda_report()

    print("\nEDA completed! Check the generated PNG files for visualizations.")

if __name__ == "__main__":
    main()