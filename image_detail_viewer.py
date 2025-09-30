#!/usr/bin/env python3
"""
Detailed Image Viewer for Medicinal Plants EDA
This script allows you to examine each image in detail with comprehensive analysis.
"""

import os
import cv2
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import pandas as pd
from pathlib import Path
import warnings
import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import seaborn as sns
from medicinal_plants_database import MedicinalPlantsDatabase

warnings.filterwarnings('ignore')

class ImageDetailViewer:
    def __init__(self, csv_path='train.csv', image_dir='Segmented Medicinal Leaf Images'):
        """
        Initialize the detailed image viewer.

        Args:
            csv_path (str): Path to the CSV file containing image paths and labels
            image_dir (str): Directory containing the images
        """
        self.csv_path = csv_path
        self.image_dir = image_dir
        self.df = None
        self.current_index = 0
        self.image_cache = {}

        # Initialize medicinal plants database
        self.plants_db = MedicinalPlantsDatabase()

        # Set up the GUI
        self.setup_gui()

        # Load data
        self.load_data()

        # Show first image
        if len(self.df) > 0:
            self.show_image(0)

    def load_data(self):
        """Load the dataset from CSV file."""
        try:
            self.df = pd.read_csv(self.csv_path)
            self.df['Image_Path'] = self.df['Image'].apply(
                lambda x: os.path.join(self.image_dir, x)
            )

            # Filter out images that don't exist
            self.df = self.df[self.df['Image_Path'].apply(os.path.exists)].reset_index(drop=True)

            print(f"Loaded {len(self.df)} valid images from {self.df['Label'].nunique()} classes")

            # Update progress label
            self.progress_label.config(text=f"Image 1 of {len(self.df)}")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to load data: {e}")

    def setup_gui(self):
        """Set up the GUI components."""
        self.root = tk.Tk()
        self.root.title("Medicinal Plants Image Detail Viewer")
        self.root.geometry("1400x900")

        # Create main frame
        self.main_frame = ttk.Frame(self.root)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Create top control panel
        self.control_frame = ttk.Frame(self.main_frame)
        self.control_frame.pack(fill=tk.X, pady=(0, 10))

        # Navigation buttons
        self.btn_first = ttk.Button(self.control_frame, text="⏪ First", command=self.show_first)
        self.btn_first.pack(side=tk.LEFT, padx=5)

        self.btn_prev = ttk.Button(self.control_frame, text="◀ Previous", command=self.show_previous)
        self.btn_prev.pack(side=tk.LEFT, padx=5)

        self.btn_next = ttk.Button(self.control_frame, text="▶ Next", command=self.show_next)
        self.btn_next.pack(side=tk.LEFT, padx=5)

        self.btn_last = ttk.Button(self.control_frame, text="Last ⏩", command=self.show_last)
        self.btn_last.pack(side=tk.LEFT, padx=5)

        # Progress label
        self.progress_label = ttk.Label(self.control_frame, text="Image 0 of 0")
        self.progress_label.pack(side=tk.LEFT, padx=20)

        # Jump to image entry
        ttk.Label(self.control_frame, text="Jump to:").pack(side=tk.LEFT, padx=(20, 5))
        self.jump_entry = ttk.Entry(self.control_frame, width=10)
        self.jump_entry.pack(side=tk.LEFT, padx=5)
        self.jump_entry.bind('<Return>', self.jump_to_image)

        self.btn_jump = ttk.Button(self.control_frame, text="Go", command=self.jump_to_image)
        self.btn_jump.pack(side=tk.LEFT, padx=5)

        # Create image display area
        self.image_frame = ttk.Frame(self.main_frame)
        self.image_frame.pack(fill=tk.BOTH, expand=True)

        # Create matplotlib figure for image display
        self.fig, self.axes = plt.subplots(2, 3, figsize=(15, 10))
        self.fig.subplots_adjust(hspace=0.3, wspace=0.3)

        self.canvas = FigureCanvasTkAgg(self.fig, master=self.image_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        # Create info panel
        self.info_frame = ttk.Frame(self.main_frame)
        self.info_frame.pack(fill=tk.X, pady=(10, 0))

        # Info text widget
        self.info_text = tk.Text(self.info_frame, height=8, wrap=tk.WORD)
        self.info_text.pack(fill=tk.X, padx=5, pady=5)

        # Scrollbar for info text
        scrollbar = ttk.Scrollbar(self.info_frame, orient=tk.VERTICAL, command=self.info_text.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.info_text.config(yscrollcommand=scrollbar.set)

    def get_image_analysis(self, img_path, label):
        """Get comprehensive analysis of a single image including medicinal plant information."""
        try:
            # Load image for technical analysis
            img = cv2.imread(img_path)
            if img is None:
                return "Error: Could not load image"

            img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            img_pil = Image.open(img_path)

            # Basic properties
            width, height = img_pil.size
            file_size = os.path.getsize(img_path)
            color_mode = img_pil.mode

            # Color statistics
            mean_colors = np.mean(img_rgb, axis=(0, 1))
            std_colors = np.std(img_rgb, axis=(0, 1))
            min_colors = np.min(img_rgb, axis=(0, 1))
            max_colors = np.max(img_rgb, axis=(0, 1))

            # Calculate additional metrics
            brightness = np.mean(img_rgb)
            contrast = np.std(img_rgb)
            saturation = np.mean(np.sqrt(((img_rgb - mean_colors)**2).sum(axis=2)))

            # Get medicinal plant information
            plant_info = self.plants_db.get_plant_info(label)

            # Create comprehensive analysis text
            analysis = f"""
=== TECHNICAL IMAGE ANALYSIS ===

File: {os.path.basename(img_path)}
Species: {label}
Dimensions: {width} x {height} pixels
File Size: {file_size/1024:.1f} KB
Color Mode: {color_mode}

=== COLOR STATISTICS ===
Red Channel:
    Mean: {mean_colors[0]:.1f}, Std: {std_colors[0]:.1f}
    Range: {min_colors[0]:.1f} - {max_colors[0]:.1f}

Green Channel:
    Mean: {mean_colors[1]:.1f}, Std: {std_colors[1]:.1f}
    Range: {min_colors[1]:.1f} - {max_colors[1]:.1f}

Blue Channel:
    Mean: {mean_colors[2]:.1f}, Std: {std_colors[2]:.1f}
    Range: {min_colors[2]:.1f} - {max_colors[2]:.1f}

=== IMAGE CHARACTERISTICS ===
Brightness: {brightness:.1f}
Contrast: {contrast:.1f}
Saturation: {saturation:.1f}
Aspect Ratio: {width/height:.2f}
Total Pixels: {width*height:,}
Color Channels: {len(img_pil.getbands())}

{'='*80}
"""

            # Add medicinal plant information if available
            if plant_info:
                analysis += f"""
=== MEDICINAL PLANT INFORMATION ===

SCIENTIFIC INFORMATION
{'-'*40}
Scientific Name: {plant_info['scientific_name']}
Family: {plant_info['family']}
Common Names: {', '.join(plant_info['common_names'])}
Origin: {plant_info['origin']}

DESCRIPTION
{'-'*40}
{plant_info['description'].strip()}

LEAF CHARACTERISTICS
{'-'*40}
"""
                chars = plant_info['leaf_characteristics']
                for characteristic, value in chars.items():
                    analysis += f"• {characteristic.title()}: {value}\n"

                analysis += f"""

TRADITIONAL USES
{'-'*40}
Primary Uses: {', '.join(plant_info['traditional_uses']['primary_uses'][:3])}

Traditional Preparations:
"""
                for prep in plant_info['traditional_uses']['traditional_preparations'][:3]:
                    analysis += f"• {prep}\n"

                analysis += f"""

MEDICINAL PROPERTIES
{'-'*40}
Active Compounds: {', '.join(plant_info['medicinal_properties']['active_compounds'][:5])}

Pharmacological Actions: {', '.join(plant_info['medicinal_properties']['pharmacological_actions'][:3])}

Therapeutic Applications: {', '.join(plant_info['medicinal_properties']['therapeutic_applications'][:3])}

CHEMICAL COMPOSITION
{'-'*40}
"""
                comp = plant_info['chemical_composition']
                for component, value in list(comp.items())[:5]:
                    analysis += f"• {component.title()}: {value}\n"

                analysis += f"""

DOSAGE & ADMINISTRATION
{'-'*40}
"""
                dosage = plant_info['dosage_and_administration']
                if 'leaf_dosage' in dosage:
                    analysis += f"Leaf Dosage: {dosage['leaf_dosage']}\n"

                analysis += "\nPrecautions: "
                for precaution in dosage['precautions'][:2]:
                    analysis += f"• {precaution} "
                analysis += "\n"

                analysis += f"""
{'='*80}
"""
            else:
                analysis += f"""
=== MEDICINAL PLANT INFORMATION ===
No detailed information available for {label} in the database.

{'='*80}
"""

            return analysis

        except Exception as e:
            return f"Error analyzing image: {e}"

    def show_image(self, index):
        """Display the image at the given index with detailed analysis."""
        if index < 0 or index >= len(self.df):
            return

        self.current_index = index
        row = self.df.iloc[index]

        img_path = row['Image_Path']
        label = row['Label']

        # Clear previous plots
        for ax in self.axes.flat:
            ax.clear()

        try:
            # Load and display main image
            img = cv2.imread(img_path)
            if img is not None:
                img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

                # Main image display
                self.axes[0, 0].imshow(img_rgb)
                self.axes[0, 0].set_title(f'Original Image\n{label}', fontsize=12, fontweight='bold')
                self.axes[0, 0].axis('off')

                # Color histogram
                colors = ['red', 'green', 'blue']
                for i, color in enumerate(colors):
                    hist = cv2.calcHist([img], [i], None, [256], [0, 256])
                    self.axes[0, 1].plot(hist, color=color, linewidth=2)
                self.axes[0, 1].set_title('Color Histogram', fontweight='bold')
                self.axes[0, 1].set_xlabel('Pixel Value')
                self.axes[0, 1].set_ylabel('Frequency')
                self.axes[0, 1].legend(['Red', 'Green', 'Blue'])
                self.axes[0, 1].grid(True, alpha=0.3)

                # Grayscale version
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                self.axes[0, 2].imshow(gray, cmap='gray')
                self.axes[0, 2].set_title('Grayscale', fontweight='bold')
                self.axes[0, 2].axis('off')

                # Edge detection
                edges = cv2.Canny(gray, 100, 200)
                self.axes[1, 0].imshow(edges, cmap='gray')
                self.axes[1, 0].set_title('Edge Detection (Canny)', fontweight='bold')
                self.axes[1, 0].axis('off')

                # Color channels
                for i, (color, channel) in enumerate(zip(['R', 'G', 'B'], [0, 1, 2])):
                    row, col = 1, i
                    self.axes[row, col].imshow(img_rgb[:, :, channel], cmap='gray')
                    self.axes[row, col].set_title(f'{color} Channel', fontweight='bold')
                    self.axes[row, col].axis('off')

                plt.tight_layout()

            # Update progress
            self.progress_label.config(text=f"Image {index + 1} of {len(self.df)}")

            # Update info panel
            analysis = self.get_image_analysis(img_path, label)
            self.info_text.delete(1.0, tk.END)
            self.info_text.insert(1.0, analysis)

        except Exception as e:
            messagebox.showerror("Error", f"Failed to load image: {e}")

        self.canvas.draw()

    def show_next(self):
        """Show next image."""
        if self.current_index < len(self.df) - 1:
            self.show_image(self.current_index + 1)

    def show_previous(self):
        """Show previous image."""
        if self.current_index > 0:
            self.show_image(self.current_index - 1)

    def show_first(self):
        """Show first image."""
        self.show_image(0)

    def show_last(self):
        """Show last image."""
        self.show_image(len(self.df) - 1)

    def jump_to_image(self, event=None):
        """Jump to a specific image number."""
        try:
            target = int(self.jump_entry.get()) - 1  # Convert to 0-based index
            if 0 <= target < len(self.df):
                self.show_image(target)
            else:
                messagebox.showwarning("Invalid Input", f"Please enter a number between 1 and {len(self.df)}")
        except ValueError:
            messagebox.showwarning("Invalid Input", "Please enter a valid number")

    def run(self):
        """Start the GUI application."""
        self.root.mainloop()

def main():
    """Main function to run the image detail viewer."""
    print("Starting Medicinal Plants Image Detail Viewer...")

    # Check if train.csv exists
    if not os.path.exists('train.csv'):
        print("Error: train.csv not found. Please run create_train_csv.py first.")
        return

    # Create and run the viewer
    viewer = ImageDetailViewer()
    viewer.run()

if __name__ == "__main__":
    main()