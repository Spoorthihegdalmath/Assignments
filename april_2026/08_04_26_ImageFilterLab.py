"""
Assignment Name : Image Filter Lab
Date: 08/04/2026
Description : Use OpenCV to grayscale, blur, detect edges and show before/after.
"""
import cv2
import matplotlib.pyplot as plt

def apply_filters(image_path):
    # Read original image
    img = cv2.imread(image_path)
    
    if img is None:
        print(f"Error: Could not load image from {image_path}")
        return

    # Convert BGR to RGB for matplotlib displaying
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # 1. Grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # 2. Blur (Gaussian)
    blurred = cv2.GaussianBlur(img, (15, 15), 0)
    blurred_rgb = cv2.cvtColor(blurred, cv2.COLOR_BGR2RGB)
    
    # 3. Detect Edges (Canny)
    edges = cv2.Canny(gray, 100, 200)

    # Show before/after
    plt.figure(figsize=(12, 8))
    
    plt.subplot(2, 2, 1)
    plt.title('Original')
    plt.imshow(img_rgb)
    plt.axis('off')
    
    plt.subplot(2, 2, 2)
    plt.title('Grayscale')
    plt.imshow(gray, cmap='gray')
    plt.axis('off')
    
    plt.subplot(2, 2, 3)
    plt.title('Blurred')
    plt.imshow(blurred_rgb)
    plt.axis('off')
    
    plt.subplot(2, 2, 4)
    plt.title('Edge Detection (Canny)')
    plt.imshow(edges, cmap='gray')
    plt.axis('off')
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    # Replace 'sample_image.jpg' with an actual image file
    apply_filters('sample_image.jpg')
