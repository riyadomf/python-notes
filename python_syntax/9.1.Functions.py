#### syntax #################################
#def name_of_function():
    #statement
    #return var
from random import randint

def coin_flip():
    if randint(0,1) == 0:
        return "Head"
    else:
        return "Tail"

print("The result is " + coin_flip())

   

### parameters ################################
def square(num):
    return num**2

print(square(9))


def full_name(first_name, last_name):
    return (f"Yout full name is {first_name} {last_name}.")

print(full_name('omar', 'faruqe'))


### default parameter ###########################

def exponent(num, power = 2):  #If power isn't specified in argument then by default it will be 2 
    return num**power

print(exponent(8))   # doesn't throw error bcs default value is given

## pop() has a default parameter if no argument is given . That is the last element



## default parameter can be function, list, dict , strings, bool .....\
def sub(a = 9, b = 4):
    return a-b

def math(a,b, fun = sub):
    return fun(a,b)

print(math(99,11))
print(math(99,11,sub))





### keyword arguments ################################### 

#if we know the name of the parameter then we could specify 
#         which argument corresponds to which particular parameter
#Gives more flexibility and used while passing a dict 
#         to a function and unpacking it

def sub(a = 9, b = 4):
    return a-b

print(sub(a = 10 , b = 8))  
print(sub(b = 8, a = 10))
print(sub(b=7))      # sub(7) assigns a = 7 . sub(b = 7) assigns b = 7




####  global ########################################

# to modify(not for accessing) a global variable inside a scope(function...), we need to specify that it's global

total = 0

def increment():
    global total    #specifying total as global bcs in the next line we are modifying it
    total+=1
    print(total)
increment()

#unnecessary to specify global if we are only accessing it



###  nonlocal #########################################
# lets us modify a parents variable in a child(nested) function

def outer():
    count = 9
    def inner():
        nonlocal count    # not local and not global. defined in outer scope
        count+=1
        return count
    return inner()

print(outer())



###  function documentation #############################
""" comment """

def say_hello():
    """ A simple function that returns hello """
    return "Hello!"
# we can get the documentation by function_name.__doc__    
print(say_hello.__doc__)
#print(print.__doc__)



############  exercise ##############################
 
def speak(animal='dog'):
    noises = {'pig':'oink', 'duck':'quack', 'cat':'meow', 'dog':'woof'}
    return noises.get(animal, '?')

print(speak("dfdf"))




################### args ##############################

### *args ######### *tuple_name
""" '*' is a special operator passed as a function parameter which gathers extra arguments as a tuple"""

def sum_all_num(*args):            # '*' is only used in parameter.we don't need it inside function
    total = 0
    for i in args:
        total+= i
    print(args)            #args is a tuple consists of remaining arguments
    return total 

print(sum_all_num(5,5,2,6,7,2))


def ensure_correct_info(*args):
    if 'Omar' in args and 'Faruqe' in args:
        return "Welcome back Omar!"
    return "Not sure who you are..."

print(ensure_correct_info())
print(ensure_correct_info(2,True, 'Omar', 'Faruqe'))





### **kwargs (key word args) #########  **dict_name
""" '**' is a special operator used as a function parameter which gathers extra keyword arguments as a dict"""

def fav_colors(**kwargs):
    print(kwargs)
    for name, color in kwargs.items():
        print(f"{name} likes {color}")
    return None


fav_colors(riyad = "cyan", colt = "purple", s = 'teal')





##################### Parameter ordering #####################################
"""
1) parameter
2) *args
3) default parameter
4) **kwargs
"""

def display_info(a,b,*args,instructor = "Colt", **kwargs):
    return [a,b,args, instructor, kwargs]

print(display_info(1,2,3,last_name = "Faruqe", job = "Data scientist"))



### Tuple unpacking #############################
""" '*' is used as an argument to a funtion to unpack/split iterables(list, tuple) 
which is later packed as tuple by '*' in parameter"""
def sum_all_num(*args):        # packs as tuple   
    total = 0
    for i in args:
        total+= i           
    return total 

nums = [3,46,3,6,2]
print(sum_all_num(*nums))       #unpacks the list/tuple


""" '**' is used as an argument to a function to unpack dict into separate keyword arguments""" 
def display_names(first, second):
    print(f"{first} says hello to {second}")

names = {"first":"colt", "second": "rusty"}
display_names(**names)      # names unpacks into first = "colt" , second = "rusty"


def add_and_multiply(a,b,c):
    print(a+b*c)

data = dict(a = 1, b = 2, c = 3)
add_and_multiply(**data)
