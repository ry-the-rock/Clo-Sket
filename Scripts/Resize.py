from PIL import Image
import sys
import os

def resize(img):
    # Resize image to a width of 20 pixels
    width, height = img.size
    new_width = 20
    new_height = int(height * (new_width / width))
    return img.resize((new_width, new_height), resample = Image.LANCZOS)

if __name__ == '__main__':
    # Path to image folder
    path = sys.argv[1]

    # Iterate through the image folder
    for root, dirs, files in os.walk(path):
        for img_name in files:

            # Save image path
            img_path = os.path.join(root, img_name)

            # Open image
            img = Image.open(img_path)

            # Resize image
            img = resize(img)

            # Save image
            img.save(img_path)