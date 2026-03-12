import cv2
import numpy as np

def analyze_skin(image):

    image = cv2.resize(image,(200,200))
    avg_color = np.mean(image,axis=(0,1))
    brightness = np.mean(avg_color)

    if brightness > 170:
        skin_type = "Dry Skin"
    elif brightness > 120:
        skin_type = "Combination Skin"
    else:
        skin_type = "Oily Skin"

    problems = []

    if brightness < 110:
        problems.append("Dark Circles")

    if brightness > 180:
        problems.append("Wrinkles")

    if brightness < 100:
        problems.append("Open Pores")

    if len(problems) == 0:
        problems.append("No major problem detected")

    return skin_type, problems