import cv2
import pandas as pd
import math
import numpy as np

# Load color dataset
colors = pd.read_csv("colors.csv")

# Load image
image = cv2.imread("image.jpg")

if image is None:
    print("Error: image.jpg not found!")
    exit()

display_image = image.copy()


# Identify nearest color name
def get_color_name(R, G, B):
    minimum = float("inf")
    color_name = "Unknown"

    for i in range(len(colors)):
        r = int(colors.loc[i, "red"])
        g = int(colors.loc[i, "green"])
        b = int(colors.loc[i, "blue"])

        distance = math.sqrt(
            (R-r)**2 + (G-g)**2 + (B-b)**2
        )

        if distance < minimum:
            minimum = distance
            color_name = colors.loc[i, "color_name"]

    return color_name


# Mouse click event
def click_event(event, x, y, flags, param):
    global display_image

    if event == cv2.EVENT_LBUTTONDOWN:
        b, g, r = image[y, x]

        R, G, B = int(r), int(g), int(b)

        color_name = get_color_name(R, G, B)

        pixel = image[y:y+1, x:x+1]
        hsv = cv2.cvtColor(pixel, cv2.COLOR_BGR2HSV)
        H, S, V = map(int, hsv[0, 0])

        print("\nColor:", color_name)
        print("RGB:", R, G, B)
        print("HSV:", H, S, V)

        display_image = image.copy()

        cv2.putText(display_image, color_name, (20, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)

        cv2.putText(display_image, f"RGB: {R}, {G}, {B}",
                    (20, 90), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (0, 0, 0), 2)

        cv2.putText(display_image, f"HSV: {H}, {S}, {V}",
                    (20, 125), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (0, 0, 0), 2)

        cv2.rectangle(display_image, (20, 150), (120, 210),
                      (B, G, R), -1)

        cv2.imshow("Color Detection", display_image)


# Create slider callback
def nothing(value):
    pass


# Create slider window
cv2.namedWindow("RGB Sliders")

cv2.createTrackbar("Red", "RGB Sliders", 0, 255, nothing)
cv2.createTrackbar("Green", "RGB Sliders", 0, 255, nothing)
cv2.createTrackbar("Blue", "RGB Sliders", 0, 255, nothing)


# Display main image
cv2.imshow("Color Detection", display_image)
cv2.setMouseCallback("Color Detection", click_event)

print("Click any color in the image.")
print("Use RGB sliders to create colors.")
print("Press ESC to exit.")

while True:

    r = cv2.getTrackbarPos("Red", "RGB Sliders")
    g = cv2.getTrackbarPos("Green", "RGB Sliders")
    b = cv2.getTrackbarPos("Blue", "RGB Sliders")

    slider_image = np.zeros((200, 400, 3), dtype=np.uint8)
    slider_image[:] = (b, g, r)

    cv2.imshow("RGB Preview", slider_image)

    key = cv2.waitKey(30) & 0xFF

    if key == 27:
        break

cv2.destroyAllWindows()
