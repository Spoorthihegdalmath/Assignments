"""
Assignment Name : Image as Numbers
Date: 06/04/2026
Description : Load an image, print shape, pixel values, channels, and explain them.
"""
import cv2
import numpy as np

def analyze_image(image_path):
    # Load the image
    img = cv2.imread(image_path)
    
    if img is None:
        print(f"Error: Could not load image from {image_path}")
        print("Please provide a valid image path.")
        return

    # Print shape
    print(f"Image Shape: {img.shape}")
    print(f"Height: {img.shape[0]} pixels")
    print(f"Width: {img.shape[1]} pixels")
    print(f"Channels: {img.shape[2]} (usually BGR in OpenCV)")

    # Print some pixel values
    print("\nSample pixel values (first 3x3 region):")
    print(img[0:3, 0:3])

    # Explain channels
    print("\nExplanation:")
    print("- The shape represents (height, width, number of channels).")
    print("- Each pixel value is represented by a combination of intensity for each channel.")
    print("- In a typical color image, there are 3 channels (Blue, Green, Red).")

if __name__ == "__main__":
    # Replace 'sample_image.jpg' with an actual image file
    analyze_image('sample_image.jpg')
