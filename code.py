# Based on hid_keyboard.py from pico-rgbkeypad
# Original Author: Martin O'Hanlon
# Original Repository: https://github.com/martinohanlon/pico-rgbkeypad
# Original License: MIT
#
# Modifications by Richter248:
# - Added custom key mappings for a variety of purposes
# - Changed colors

# https://github.com/martinohanlon/pico-rgbkeypad/blob/main/examples/hid_keyboard.py

# This example uses CircuitPython and needs the adafruit_hid library
# Download the library bundle from https://learn.adafruit.com/welcome-to-circuitpython/circuitpython-libraries
# Copy adafruit_hid directory to the lib directory on the pico
# You are going to need the rgbkeypad code as well so copy it into the top of this example

import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode
from rgbkeypad import RGBKeypad
from random import randint
# map the position of the keys on the RGBKeypad to keyboard strokes
# circuitpython keycodes can be found here - 
#   https://github.com/adafruit/Adafruit_CircuitPython_HID/blob/master/adafruit_hid/keycode.py
DEBUG_MAP = {
    (0,0): (Keycode.ZERO, Keycode.COMMA,Keycode.ZERO,),
    (1,0): (Keycode.ONE, Keycode.COMMA,Keycode.ZERO,),
    (2,0): (Keycode.TWO, Keycode.COMMA,Keycode.ZERO,),
    (3,0): (Keycode.THREE, Keycode.COMMA,Keycode.ZERO,),
    (0,1): (Keycode.ZERO, Keycode.COMMA,Keycode.ONE,),
    (1,1): (Keycode.ONE, Keycode.COMMA,Keycode.ONE,),
    (2,1): (Keycode.TWO, Keycode.COMMA,Keycode.ONE,),
    (3,1): (Keycode.THREE, Keycode.COMMA,Keycode.ONE,),
    (0,2): (Keycode.ZERO, Keycode.COMMA,Keycode.TWO,),
    (1,2): (Keycode.ONE, Keycode.COMMA,Keycode.TWO,),
    (2,2): (Keycode.TWO, Keycode.COMMA,Keycode.TWO,),
    (3,2): (Keycode.THREE, Keycode.COMMA,Keycode.TWO,),
    (0,3): (Keycode.ZERO, Keycode.COMMA,Keycode.THREE,),
    (1,3): (Keycode.ONE, Keycode.COMMA,Keycode.THREE,),
    (2,3): (Keycode.TWO, Keycode.COMMA,Keycode.THREE,),
    (3,3): (Keycode.THREE, Keycode.COMMA,Keycode.THREE,),
}

KEYBOARD_MAP = {
    (0,0): (Keycode.SHIFT, Keycode.M,), #0
    (1,0): (Keycode.A,), #1
    (2,0): (Keycode.R,), #2
    (3,0): (Keycode.T,), #3
    (0,1): (Keycode.SHIFT, Keycode.W,), #4
    (1,1): (Keycode.O,), #5
    (2,1): (Keycode.Z,), #6 
    (3,1): (Keycode.X,), #7
    (0,2): (Keycode.SHIFT, Keycode.E,), #8
    (1,2): (Keycode.R,), #9
    (2,2): (Keycode.E,), #A
    (3,2): (Keycode.SHIFT, Keycode.ONE,), #B
    (0,3): (Keycode.SHIFT, Keycode.TWO,), #C
    (1,3): (Keycode.SHIFT, Keycode.THREE,), #C
    (2,3): (Keycode.SHIFT, Keycode.FOUR,), #C
    (3,3): (Keycode.SHIFT, Keycode.FIVE,), #F
}

FULCRUMSTART_MAP = {
    (0,0): (Keycode.RIGHT_SHIFT, Keycode.L,), # Electrical Power
    (1,0): (Keycode.RIGHT_CONTROL,Keycode.L), # Nav Lights
    (2,0): (Keycode.CONTROL,Keycode.C), # Canopy
    (3,0): (Keycode.RIGHT_SHIFT,Keycode.HOME,), #ENg Start
    (0,1): (Keycode.B), 						#Airbrake
    (1,1): (Keycode.SHIFT,Keycode.F,), #Flaps
    (2,1): (Keycode.G,), #Gear
    (0,2): (Keycode.SHIFT, Keycode.E,),
    (1,2): (Keycode.R,),
    (2,2): (Keycode.E,),
    (3,2): (Keycode.SHIFT, Keycode.ONE,),
    (3,3): (Keycode.RIGHT_CONTROL,Keycode.P) #unfold wings
}

FLANKERD_MAP = {
    (0,0): (Keycode.RIGHT_ALT, Keycode.M,), #0
    (1,0): (Keycode.A,), #1
    (2,0): (Keycode.R,), #2
    (3,0): (Keycode.T,), #3
    (0,1): (Keycode.SHIFT, Keycode.W,), #4
    (1,1): (Keycode.O,), #5
    (2,1): (Keycode.Z,), #6 
    (3,1): (Keycode.X,), #7
    (0,2): (Keycode.SHIFT, Keycode.E,), #8
    (1,2): (Keycode.R,), #9
    (2,2): (Keycode.E,), #A
    (3,2): (Keycode.SHIFT, Keycode.ONE,), #B
    (0,3): (Keycode.SHIFT, Keycode.TWO,), #C
    (1,3): (Keycode.SHIFT, Keycode.THREE,), #C
    (2,3): (Keycode.SHIFT, Keycode.FOUR,), #C
    (3,3): (Keycode.SHIFT, Keycode.FIVE,), #F
}

AUDACITY_MAP = {
    (0,0): (Keycode.R,), #0
    (1,0): (Keycode.SPACE,), #1
    (2,0): (Keycode.LEFT_CONTROL,Keycode.A,), #2
    (3,0): (Keycode.DELETE,), #3
    (0,1): (Keycode.SHIFT, Keycode.W,), #4
    (1,1): (Keycode.O,), #5
    (2,1): (Keycode.Z,), #6 
    (3,1): (Keycode.X,), #7
    (0,2): (Keycode.SHIFT, Keycode.E,), #8
    (1,2): (Keycode.R,), #9
    (2,2): (Keycode.E,), #A
    (3,2): (Keycode.SHIFT, Keycode.ONE,), #B
    (0,3): (Keycode.SHIFT, Keycode.TWO,), #C
    (1,3): (Keycode.SHIFT, Keycode.THREE,), #C
    (2,3): (Keycode.SHIFT, Keycode.FOUR,), #C
    (3,3): (Keycode.SHIFT, Keycode.FIVE,), #F
}

SATISFACTORY_MAP = {
    (0,0): (Keycode.SHIFT, Keycode.M,), #0
    (1,0): (Keycode.A,), #1
    (2,0): (Keycode.R,), #2
    (3,0): (Keycode.T,), #3
    (0,1): (Keycode.SHIFT, Keycode.W,), #4
    (1,1): (Keycode.O,), #5
    (2,1): (Keycode.Z,), #6 
    (3,1): (Keycode.X,), #7
    (0,2): (Keycode.SHIFT, Keycode.E,), #8
    (1,2): (Keycode.R,), #9
    (2,2): (Keycode.E,), #A
    (3,2): (Keycode.SHIFT, Keycode.ONE,), #B
    (0,3): (Keycode.SHIFT, Keycode.TWO,), #C
    (1,3): (Keycode.SHIFT, Keycode.THREE,), #C
    (2,3): (Keycode.SHIFT, Keycode.FOUR,), #C
    (3,3): (Keycode.SHIFT, Keycode.FIVE,), #F
}

FIREFOX_MAP = {
    (0,0): (Keycode.LEFT_ALT, Keycode.ENTER,), #0
    (1,0): (Keycode.CONTROL,Keycode.SHIFT, Keycode.M,), #1
    (2,0): (Keycode.R,), #2
    (3,0): (Keycode.T,), #3
    (0,1): (Keycode.SHIFT, Keycode.W,), #4
    (1,1): (Keycode.O,), #5
    (2,1): (Keycode.Z,), #6 
    (3,1): (Keycode.X,), #7
    (0,2): (Keycode.SHIFT, Keycode.E,), #8
    (1,2): (Keycode.R,), #9
    (2,2): (Keycode.E,), #A
    (3,2): (Keycode.SHIFT, Keycode.ONE,), #B
    (0,3): (Keycode.SHIFT, Keycode.TWO,), #C
    (1,3): (Keycode.SHIFT, Keycode.THREE,), #C
    (2,3): (Keycode.SHIFT, Keycode.FOUR,), #C
    (3,3): (Keycode.SHIFT, Keycode.FIVE,), #F
}

KEYBOARD_MAP = FIREFOX_MAP
# what colors to use if an assigned/unassigned key is pressed
VALID_KEY_COLOR = (0, 0, 255)
INVALID_KEY_COLOR = (255, 0, 0)
SATIS_COLOR = (255, 69, 0)

LAV_COLOR = (191,148,228)

keypad = RGBKeypad()
kbd = Keyboard(usb_hid.devices)

while True:
    # loop through all the keys
    for key in keypad.keys:
        # has a key been pressed?
        if key.is_pressed():
            # does this key have a keyboard mapping
            print("key", key.x, key.y, "pressed")
            
            if (key.x, key.y) in KEYBOARD_MAP.keys():
                # debug - print out the keyboard strokes
                
                key.color = VALID_KEY_COLOR
                # send the keyboard strokes
                kbd.send(*KEYBOARD_MAP[(key.x, key.y)]) 
            else:
                key.color = INVALID_KEY_COLOR
            
            # what for the key to be released
            while key.is_pressed():
                pass
            key.clear()
            
        else:
            if (key.x, key.y) in KEYBOARD_MAP.keys():
                #key.color = SATIS_COLOR = (255, 69, 0)
                #key.color = LAV_COLOR
                if key.x == 0:
                    key.color = SATIS_COLOR
                if key.x == 1:
                    key.color = (255, 255, 255)
                if key.x == 2:
                    key.color = (212, 97, 166)
                if key.x == 3:
                    key.color = (165, 0, 98)
#                 key.color = (
#                     randint(0,255),
#                     randint(0,255),
#                     randint(0,255)
#                     )
