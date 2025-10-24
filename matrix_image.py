import board
import neopixel
from PIL import Image
import time

# -----------------
# CONFIGURATION
# -----------------
MATRIX_WIDTH = 8      # We're displaying on an 8x8 matrix
MATRIX_HEIGHT = 8
LED_COUNT = MATRIX_WIDTH * MATRIX_HEIGHT
LED_PIN = board.D18   # GPIO18

# Matrix Layout
ZIGZAG = False
VERTICAL = True  # False if matrix is horizontal

# -----------------
# Initialize NeoPixel
# -----------------
pixels = neopixel.NeoPixel(LED_PIN, LED_COUNT, brightness=0.1, auto_write=False)

# -----------------
# Convert 2D (x, y) to 1D NeoPixel index
# -----------------
def xy_to_index(x, y):
    if VERTICAL:
        x, y = y, x  # Rotate image 90°

    if ZIGZAG:
        if y % 2 == 0:
            return y * MATRIX_WIDTH + x
        else:
            return y * MATRIX_WIDTH + (MATRIX_WIDTH - 1 - x)
    else:
        return y * MATRIX_WIDTH + x

# -----------------
# Display a cropped image portion (8x8 from a 16x8)
# -----------------
def display_half_image(path):
    # Load full image as 16x8
    img = Image.open(path).convert('RGB')
    img = img.resize((8, 8))  # Full size is 16x8

    # Crop right half (pixels 64 to 127), i.e., columns 8 to 15
    img_cropped = img.crop((0, 0, 8, 8))  # (left, top, right, bottom)

    # Send pixels to matrix
    for y in range(MATRIX_HEIGHT):
        for x in range(MATRIX_WIDTH):
            r, g, b = img_cropped.getpixel((x, y))
            idx = xy_to_index(x, y)
            pixels[idx] = (255-r, 255-g, 255-b)
            

    pixels.show()

# -----------------
# MAIN
# -----------------
try:
    display_half_image("image.png")
    time.sleep(10)

    # Clear
    #pixels.fill((0, 0, 0))
    #pixels.show()

except KeyboardInterrupt:
    pixels.fill((0, 0, 0))
    pixels.show()

