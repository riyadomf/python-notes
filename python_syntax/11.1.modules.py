##### built-in function ##############################


# python documentation help


from pyfiglet import figlet_format
from termcolor import colored
import termcolor
import random  # same as from random import *
import random as r  # same as from random import *
from random import choice
from random import choice as c
from random import shuffle
from random import shuffle as s

print(c(['a', 'e', 'f']))


##### custom modules example ############################

"""A python file named 'file1.py' can be imported by:
    import file1
       or
    from file1 import function_from_file1
"""


# external modules ##################################### PyPI: python package index

# dir(module)      : returns the attributes of the module

print(dir(termcolor))

# help(module)      : returns documentation
# help(termcolor)   # termcolor should be imported first


text = colored("Hi there!", color='cyan')
print(text)

text = colored("Hi there!", color='grey', on_color='on_white')
print(text)

text = colored("Hi there!", color='white', on_color='on_cyan',
               attrs=["blink", "underline"])
print(text)


### ASCII Art exercide  ######################################
# import pyfiglet
# print(help(pyfiglet.figlet_format))


def print_art(msg, color):
    # using tuples instead of list, because it's lightweight
    available_color = ('red', 'green', 'yellow', 'blue',
                       'magenta', 'cyan', 'white')
    if color not in available_color:
        color = 'cyan'

    ascii_art = figlet_format(msg)
    colored_ascii = colored(ascii_art, color=color)
    print(colored_ascii)


msg = input("What message do you want to print?  ")
color = input("What color?  ")
print_art(msg, color)





####    __name__      variable ##############################
""" Every python file/module has a __name__  variable.
    If the file is the main file being run, then __name__ = '__main__'
    else if its imported, then __name__ =  file_name/ module_name.
    
    when we use import, python:
    1) Tries to find the module (throws error if it fails)
    2) Runs the code inside of the module (that is being imported).  
    To prevent running the code inside of the module while importing,
    we could use below code on that module:
                  if __name__ == "__main__" :
                      the code of imported file
                 
"""

from __name__say_hi import say_hi             ##while importing say_hi, the code inside say_hi module is being run
print(f"The name is {__name__}!")
say_hi() 