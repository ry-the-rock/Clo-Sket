import sys
import os
from PIL import Image
import subprocess

def trim(img_path):
    # Apply blur
    command1 = "magick " + img_path + " -blur 1x15 " + img_path
    # Apply fuzz
    command2 = "magick " + img_path + " -fuzz 15% " + img_path
    # Trim to content
    command3 = "magick " + img_path + " -trim +repage " + img_path
    subprocess.run(command1)
    subprocess.run(command2)
    subprocess.run(command3)


def resize(img):
    # Resize image to have a width of 224 pixels and a proportional height
    width, height = img.size
    new_width = 224
    new_height = int(height * (new_width / width))
    return img.resize((new_width, new_height))


def otsu_threshold(grey):
    # FUNCTION SOURCE
    # https://pillowpython.com/guides/black-and-white/#pick-the-threshold-automatically-otsu

    # Determine the best threshold level for a greyscale image using Otsu's method
    hist = grey.histogram()
    total = sum(hist)
    sum_all = sum(i * h for i, h in enumerate(hist))
    best_t, best_var, w0, sum0 = 0, 0.0, 0, 0
    for t in range(256):
        w0 += hist[t]
        if w0 == 0 or w0 == total:
            continue
        sum0 += t * hist[t]
        m0, m1 = sum0 / w0, (sum_all - sum0) / (total - w0)
        var = w0 * (total - w0) * (m0 - m1) ** 2
        if var > best_var:
            best_t, best_var = t, var
    return best_t

if __name__ == '__main__':
    # Path to image directory 
    img_dir = sys.argv[1]

    # Iterate through files
    for root, dirs, files in os.walk(img_dir):
        for img_name in files:

            # Save image path
            img_path = os.path.join(root, img_name)

            #~~RESIZE
            # Open image
            img = Image.open(img_path)
            # Resize
            img = resize(img)
            # Save resized image
            img.save(img_path)
            # Close image
            img.close()
            #~~RESIZE END


            #~~TRIM BEFORE THRESHOLDING
            # Get current image size
            img = Image.open(img_path)
            prev_width, prev_height = img.size
            img.close()
            # Trim image
            trim(img_path)
            # Get new image size
            img = Image.open(img_path)
            new_width, new_height = img.size
            img.close()
            # Keep trimming image until previous size equals new size
            while(prev_width != new_width or prev_height != new_height):

                # Update previous size variables
                prev_width = new_width
                prev_height = new_height

                # Trim images
                trim(img_path)

                # Update new size variables
                img = Image.open(img_path)
                new_width, new_height = img.size
                img.close()
            #~~TRIM BEFORE THRESHOLDING END 


            #~~THRESHOLDING
            # Open image
            img = Image.open(img_path)
            # Convert image to grayscale
            grey = img.convert('L')
            # Get threshold value
            t = otsu_threshold(grey)
            # Apply threshold value
            img = grey.point(lambda v: 255 if v > t else 0, mode="1")
            # Save thresholded image
            img.save(img_path)
            # Close image
            img.close()
            #~~THRESHOLDING END

            #~~TRIM AND THRESHOLDING
            # Get current image size
            img = Image.open(img_path)
            prev_width, prev_height = img.size
            img.close()
            # Trim image
            trim(img_path)
            # Get new image size
            img = Image.open(img_path)
            new_width, new_height = img.size
            img.close()
            # Keep thresholding and trimming image until previous size equals new size
            while(prev_width != new_width or prev_height != new_height):
                
                # Update previous size variables
                prev_width = new_width
                prev_height = new_height

                # Open image
                img = Image.open(img_path)
                # Convert image to grayscale
                grey = img.convert('L')
                # Get threshold value
                t = otsu_threshold(grey)
                # Apply threshold value
                img = grey.point(lambda v: 255 if v > t else 0, mode="1")
                # Save thresholded image
                img.save(img_path)
                # Close image
                img.close()

                # Trim images
                trim(img_path)

                # Update new size variables
                img = Image.open(img_path)
                new_width, new_height = img.size
                img.close()   
            #~~TRIM AND THRESHOLDING END


            #~~THRESHOLDING FINAL
            # Open image
            img = Image.open(img_path)
            # Convert image to grayscale
            grey = img.convert('L')
            # Get threshold value
            t = otsu_threshold(grey)
            # Apply threshold value
            img = grey.point(lambda v: 255 if v > t else 0, mode="1")
            # Save thresholded image
            img.save(img_path)
            #~~THRESHOLDING FINAL END

