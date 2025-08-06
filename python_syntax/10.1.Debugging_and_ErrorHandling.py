#######  Types of error #########################
""" SyntaxError      : Incorrect syntax
    NameError        : variable isn't defined(assigned)
    
    TypeError        : operation or function is applied to wrong type   
    ValueError       : when a built-in operation or function receives an argument that 
                       has the right type but an inappropriate value.    int('f')
    IndexError       : occurs when accessing a list using an invalid index
    KeyError         : occurs when accessing a dictionary using a unavailable key
    
    AttributeError   : when an object doesn't have specific attribute .   "".joint() 

    ZeroDivisionError:
    .....
"""



###### raise "ErrorType"('print')    : Raise own exception  ########################## # Throw in java

# raise Exception('Generic Exception')
# raise ValueError('Invalid')
# raise AttributeError("Game Over")

def colorize(text, color):
    colors = [ 'purple', 'red', 'cyan']
    if type(text) is not str:
        raise TypeError("Text must be instance of str")
    if type(color) is not str:
        raise TypeError("Color must be instance of str")
    if color not in colors:
        raise ValueError('Color is invalid')
    print(f"Printed {text} in {color}")

colorize('hello', 'cyan')




######  Handle errors ##############################################
""" try:
    except:
    else:
    finally:
"""


### try except
try:
    foobar                  # monitored block, where the error may occur
except:                     # catches every error but can't identify what went wrong
    print("problem") 

#
try:
    riyad
except NameError:           #if the error is NameError then this block runs
    print('you tried to use a variable that was never declared')

#
d = { 'name': 'Ricky'}
7
def get(d, key):                     #get function works like dict.get() method.
    try:
        return d[key]                # d['city'] throws KeyError but it's handled
    except KeyError:
        return None

print(get(d, 'city'))



###  else    : else block runs when except doesn't run(when no Error occurs on try)
###  finally : Runs no matter what! 


# try:
#     num = int(input("Enter a num: "))
# except ValueError:
#     print("That's not a number!")
# else:
#     print("else block")
# finally:
#     print("Runs no matter what!")



# 
# while True:
#     try:
#     	num = int(input("Enter a num: "))
#     except ValueError:
#         print("That's not a number!")
#     else:
#         print("Good job!")
#         break
#     finally:
#         print("Runs no matter what!")
# print("Rest of game logic runs.")






#
def divide(a,b):
    try:
        result =  a/b
    except ZeroDivisionError:
        print("Don't divide by zero please!")
    except TypeError as err:                          # we can print the error type by as and print
        print("a and b must be int or float")
        print(err)
    else: 
        print(f"{a} divided by {b} is {result} .")

# we can except more than one error in a single line using a tuple.
# but in that case it's hard to know what specific error occured without printing the error.
"""
except (ZerodivisionError, TypeError) as err:
    statement
    print(err)
"""

print(divide(1,'10'))
print(divide(1,0))
print(divide(1,10))






#### Debugging with pdb  ################### pdb.set_trace() #######
""" sets breakpoints """
#import pdb
#pdb.set_trace() 
    
    #or

#import pdb; pdb.set_trace()

""" Common pdb commands:
    (Arrow points to the line that will run next)
    (we can type any existing variable as command and the value will be printed)
    
    l                :(list)
    n                :(next line executes)
    p  variable_name :(used to print a variable when it's name is same as pdb command)
    c                :(finishes debugging and executes rest of the code . better then q (quits instantly).   )
"""

#

first = "First"
second = "Second"
import pdb; pdb.set_trace()
result = first + second
third  = "Third"
result+=third
print(result) 


#
l = 10
import pdb; pdb.set_trace()   # p l : command is used to print l
n = 11