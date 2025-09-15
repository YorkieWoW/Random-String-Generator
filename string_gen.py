#! /usr/bin/python3

import time
import random 
from random import randint

print("Welcome to Slightly More Secure random string generation v1.0")

chars = "AaĀāĂăĄąĆćĈĉĊċČčĎďĐđĒēĔαβγδεζηθικλμνξοπρστυφχψωĕĖėĘęĚěĜĝĞğBbCcDdEeFfGgHhJjHhIiJjKkÀÁÂÃÄÅÆÇÈÉÊËÌÍÎàáâãäåæçèéêëìíîïðñòóôõöøùúûüýþÿÏÐÑÒÓÔÕÖØÙÚёÛÜÝÞßLlMmNnOoPpQqRrSsTtUuVΑЁΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨvWwXxYyZz.,;#]абвгдежзийклмнопрстуфхцчшщъыьэюя[}{=+_-0987654321!£$€¥₽₹₩%^&*`¬" #chars used for string generation

while True: #wrap in try except block for error handling. Input needs to be int
    try:
        number = input("How many strings would you like to generate?")
        number = int(number) 
        break
    except ValueError:
        print("You must enter an integer, e.g. 2.")
    except Exception as e:
        print(f"Other exception raised: {e}")
        
while True: #wrap in try except block for error handling. Input needs to be int
    try:
        length = input("How many characters would you like your string to be?")
        length = int(length) 
        break
    except ValueError:
        print("You must enter an integer, e.g. 4.")
    except Exception as e:
        print(f"Other exception raised: {e}")

for str in range(number): #main loop
    strings = ""
    print("#### Generating secure strings... please wait ####")
    time.sleep(randint(1,10)) #randsleep
    for p in range(length):
        strings += random.choice(chars) #pick random string
    print(strings)

print("######## Done ########")
