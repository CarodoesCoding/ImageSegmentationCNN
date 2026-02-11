# Code der die Grauergebnisse des U-Net Netzwerks in Schwarz oder Weiße Pixel konvertiert

from PIL import Image, ImageDraw
import numpy as np
import cv2
from matplotlib import pyplot as plt
import os
import glob

def main():
    
    for filepath in glob.glob(f"path/*"): #path wo die Bilder hergeholt werden sollen
        img = Image.open(filepath).convert("L")
        img_arr = np.array(img)
        img_arr = make_mask(img_arr, img)
        imgBW = imgBW = Image.fromarray(img_arr)
        filepath = filepath.split("\\")
        
        png_filepath = f"path/{os.path.splitext(filepath[1])[0]}.png" # Path so wie Bilder gespeichert werden sollen
        imgBW.save(png_filepath, "PNG")




def make_mask(arr, image):
    for x in range(image.size[0]):
        for y in range(image.size[1]):
            color = arr[x, y]
            if color > 90:
                arr[x, y] = 255
            else:
                arr[x, y] = 0
    return arr

main()
