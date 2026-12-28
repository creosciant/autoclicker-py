# my sister asked me to make an autoclicker

import time
import threading
from pynput.mouse import Button, Controller
from pynput import keyboard

# how this shi should work:
"""
first thing:
something that captures the mouse
a loop that keeps repeating so long as its on
probably some memory manip shit so we can stop
"""

# key = None

mouse = Controller()

clicking = False
running = True
delay = 1

# def start_loop(key, clicking):
#     if key == 'S' or key == 's' and running == True:
#         clicking = True
#         return clicking
#     return clicking

# def stop_loop(key, clicking):
#     if key == 'X' or key == 'x' and running == True:
#         clicking = False
#         return clicking
#     return clicking

# def start_loop(key, clicking):
#     if key == keyboard.KeyCode.from_char('s') or key == keyboard.KeyCode.from_char('S') and running == True:
#         print('starting loop')
#         clicking = True
#         return clicking
#     return clicking

# def stop_loop(key, clicking):
#     if key == keyboard.KeyCode.from_char('x') or key == keyboard.KeyCode.from_char('X') and running == True:
#         print('stopping loop')
#         clicking = False
#         return clicking
#     return clicking

def click_loop():
# def click_loop(key):
    print("click loop running")
    # while clicking:
    #     mouse.press(Button.left)
    #     mouse.release(Button.left)
    #     time.sleep(delay)
    #     main()
    mouse.press(Button.left)
    mouse.release(Button.left)
    time.sleep(delay)
    # main(key)

t = threading.Thread(target=click_loop)  
t.start()
t.join() # forgot this -> basically blocks the program from ending until the thread finishes

# def main(clicking, running, key):
# def main(key):
#     global running, clicking # wow i forgot basic python fundamentals
    # without that ^ i get:
    # File "c:\Users\keykj\Downloads\autoclicker_py\main.py", line 89, in on_press
    #     main()
    #     ~~~~^^
    # File "c:\Users\keykj\Downloads\autoclicker_py\main.py", line 60, in main
    #     while running:
    #         ^^^^^^^
    #   File "c:\Users\keykj\Downloads\autoclicker_py\main.py", line 76, in main
    # if clicking == True:
    #    ^^^^^^^^
    # UnboundLocalError: cannot access local variable 'running' where it is not associated with a value
    
    # while running:
        
        # threads can only be started once
        
        # print("main function running")
        
        # if clicking == True:
            # t = threading.Thread(click_loop)
            # t = threading.Thread(target=click_loop)  
            # t.start()
            # t.join() # forgot this -> basically blocks the program from ending until the thread finishes
            
            # click_loop()
            # click_loop(key)
            
        # start_loop(key, clicking)
        # stop_loop(key, clicking)    
    
        # clicking = start_loop(key, clicking)
        # clicking = stop_loop(key, clicking)
        
        # if key == keyboard.KeyCode.from_char('q') or key == keyboard.KeyCode.from_char('Q') and running == True:
        #     print('Bye!')
            # listener.stop()
            # running = False

def on_press(key):
    try:
        print(key, repr(key), type(key))#-> for checking what key_char returns
        # main(key)
        # main(clicking, running, key)
    except AttributeError:
        print('Entered {}'.format(key))

# with keyboard.Listener(on_press=on_press) as listener:
#     print('Keyboard is listening for input...')
#     listener.join()

# this function is iterator style, doesnt actually loop
with keyboard.Events() as events:
    for event in events:
        # unique behavior: the initial press of the key the loop only happens once and stops after it releases, but long-pressing it creates an actual clicking loop
        if isinstance(event, keyboard.Events.Press): # filter so it only accepts keyboard presses
            if event.key == keyboard.KeyCode.from_char('s') or event.key == keyboard.KeyCode.from_char('S'):
                click_loop()
            if event.key == keyboard.KeyCode.from_char('x') or event.key == keyboard.KeyCode.from_char('X'):
                break
            

# def start_listener(key, clicking):
#     if key == "S" or key == "s" and running == True:
#         clicking = True

# def start_listener(key, clicking):
#     if key == "S" or key == "s" and running == True:
#         clicking = True
#         return clicking 
#     else:
#         print('Unacceptable input!')
#         start_listener(key, clicking)

# def start_loop(key, clicking):
#     if key == 'S' or key == 's' and running == True:
#         clicking = True
#         return clicking 
#     else:
#         print('Unacceptable input!')
        
# def stop_listener(key, clicking):
#     if key == "X" or key == "x" and running == True:
#         clicking = False

# def stop_listener(key, clicking):
#     if key == "X" or key == "x" and running == True:
#         clicking = False
#         return clicking
#     else:
#         print('Unacceptable input!')
#         stop_listener(key, clicking)

# def stop_loop(key, clicking):
#     if key == 'X' or key == 'x' and running == True:
#         clicking = False
#         return clicking
#     else:
#         print('Unacceptable input!')
        
# t = threading.Thread(click_loop)
# t = threading.Thread(target=click_loop)  
# t.start()
      
# def on_press(key):
#     try:
#         return str(key)s
#     except AttributeError:
#         print('Entered {}'.format(key))

# def on_press(key):
#     try:
#         key_char = str(key) -> useless because key already returns the char of the key "observed"
#         print(repr(key_char)) -> for checking what key_char returns
#         main(clicking, running, key_char)
#     except AttributeError:
#         print('Entered {}'.format(key))
    
# listener = keyboard.Listener(on_press=on_press)

# listener.start()

# print('Keyboard is listening for input...')
# listener.wait() # so listener thread gets ready to capture keys

# listener.join() # same as t.join()

# ---

# listener.start()

# print('Keyboard is listening for input...')
# listener.wait() # so listener thread gets ready to capture keys