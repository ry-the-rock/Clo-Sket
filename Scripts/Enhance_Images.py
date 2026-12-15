import sys
import os
from PIL import Image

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
    # Path to source directory containing original images
    prev_version_dir = sys.argv[1]

    # Path to destination directory for containing thresholded and/or cropped images
    new_version_dir = sys.argv[2]

    for root, dirs, files in os.walk(prev_version_dir):
        for img_name in files:
            # Open image
            img = Image.open(os.path.join(root, img_name))


            # THRESHOLDING
            # Convert image to grayscale
            grey = img.convert('L')

            # Get threshold value
            t = otsu_threshold(grey)

            # Apply threshold value
            img = grey.point(lambda v: 255 if v > t else 0, mode="1")
            

            # RESCALE
            img = resize(img)


            # Create new image path             
            split_img_name = img_name.split('_')
            group = split_img_name[0]
            clothing_type = split_img_name[1]
            new_img_path = os.path.join(new_version_dir, group, clothing_type, img_name)

            # Save new image
            img.save(new_img_path)


