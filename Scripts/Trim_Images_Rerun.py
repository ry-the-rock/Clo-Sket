import sys
import os
from PIL import Image
import subprocess

def trim(img_path):
    # Crop image to content boundaries
    command = "magick " + img_path + " -trim +repage " + img_path
    subprocess.run(command)


if __name__ == '__main__':
    # Path to image directory 
    img_dir = sys.argv[1]


    for root, dirs, files in os.walk(img_dir):
        for img_name in files:

            # Save image path
            img_path = os.path.join(root, img_name)

            # TRIM
            trim(img_path)
