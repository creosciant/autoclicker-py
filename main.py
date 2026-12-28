import time
import threading
from pynput.mouse import Button, Controller
from pynput import keyboard

mouse = Controller()

last_key = None

clicking = False
# running = True
delay = 0.1

def start_loop(key, clicking):
    if key == keyboard.KeyCode.from_char('s') or key == keyboard.KeyCode.from_char('S'): # and running == True:
        print('starting loop')
        clicking = True
        return clicking
    return clicking
    
def stop_loop(key, clicking):
    if key == keyboard.KeyCode.from_char('x') or key == keyboard.KeyCode.from_char('X'): # and running == True:
        print('stopping loop')
        clicking = False
        return clicking
    return clicking

def click_loop():
    print("click loop running")
    mouse.press(Button.left)
    mouse.release(Button.left)
    time.sleep(delay)
    
def main(key):
    # global running, clicking
    global clicking
    
    print('main func accessed')
    
    # while running:
    if clicking == True:
        t = threading.Thread(target=click_loop)
        t.start()
        t.join()
        
        click_loop()
    
    clicking = start_loop(key, clicking)
    clicking = stop_loop(key, clicking)
    
    # if key == keyboard.KeyCode.from_char('q') or key == keyboard.KeyCode.from_char('Q') and running == True:
    #     print('Bye!')
    #     listener.stop()
    #     listener.join()
    #     running = False

def on_press(key):
    try:
        global last_key
        print(key, repr(key), type(key))
        last_key = key
        
        if key == keyboard.Key.esc:
            print('Bye!')
            listener.stop()
            return False
    except AttributeError:
        print('Entered {}'.format(key))

listener = keyboard.Listener(on_press=on_press)
listener.start()

print('Keyboard is listening for input...')
listener.wait() # wait for the thread to actually spin up

#TODO: listener.join() somewhere to prevent race condition

while listener.running:
    if last_key is not None:
        print('listener is still running')
        main(last_key)
        # last_key = None -> prematurely stops the loop from happening
    


