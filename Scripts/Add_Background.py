from PIL import Image
import sys
import os

def add_background(img):
    # Create white canvas
    background = Image.new(mode = "RGB", size = (20,71), color = (255,255,255))

    # Get image width
    img_width = img.size[0]

    # Get coordinates to place image on top center
    x_pos = int(10-(img_width/2))
    y_pos = 0

    # Paste image onto canvas
    background.paste(img,(x_pos, y_pos))

    # Return canvas with image
    return background

if __name__ == '__main__':
    # Path to image directory
    img_dir = sys.argv[1]

    for root, dirs, files in os.walk(img_dir):
        for img_name in files:

            # Save image path
            img_path = os.path.join(root, img_name)

            # Open image
            img = Image.open(img_path)

            # Store result of add_background
            new_img = add_background(img)

            # Save result
            new_img.save(img_path)