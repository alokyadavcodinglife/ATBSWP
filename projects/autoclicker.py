from pynput.mouse import Button, Controller as MouseController
from pynput.keyboard import Key, Controller as KeyboardController
import time

mouse = MouseController()
keyboard = KeyboardController()

time.sleep(2)

for i in range(1,10000):
    mouse.click(Button.left)
    time.sleep(0.02)
