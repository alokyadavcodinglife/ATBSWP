from pynput.mouse import Controller
import time

mouse = Controller()

time.sleep(2)
position = mouse.position
print(f"Current mouse position: {position}")
