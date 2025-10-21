from pynput.mouse import Button, Controller as MouseController
from pynput.keyboard import Key, Controller as KeyboardController
import time

mouse = MouseController()
keyboard = KeyboardController()

# Optional delay
time.sleep(2)

# Move mouse to a position
mouse.position = (1016.64453125, 169.9296875)

mouse.click(Button.left)



# Release shift
keyboard.press('w')

time.sleep(0.35)

keyboard.release('w')

mouse.move(1000, 50)

keyboard.press('d')

time.sleep(3)

keyboard.release('d')

keyboard.press('a')

time.sleep(0.2)

keyboard.release('a')

keyboard.press('e')

keyboard.press('w')

keyboard.press(Key.space)

time.sleep(0.3)

keyboard.release(Key.space)

time.sleep(2.7)



keyboard.release('w')


keyboard.release('e')

