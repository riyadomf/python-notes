
### passing function as argument to other function ##############

def sum(n, func):
    total = 0
    for num in range(1,n+1):
        total += func(num)
    return total

def square(n):
    return n*n

def cube(n):
    return n*n*n

print(sum(4, square))
print(sum(4, cube))

del sum



### we can nest functions inside one another ########################
from random import choice

def greet(person):
    def get_mood():
        msg = choice(("Hello there ", "Go away ", "I love u "))
        return msg
    
    return get_mood() + person 

print(greet("valkyrie"))


### we can return function from other function

def make_laugh_func():
    def get_laugh():
        l = choice(("HAHAHAHA", "lol", "hehehehehe"))
        return l
    return get_laugh

laugh = make_laugh_func()   #this returns a function name
print(laugh())



### closure: Inner  function can access outer function scope. ############################

def  make_laugh_at_func(person):
    def get_laugh():
        laugh = choice(("HAHAHAHA", "lol", "hehehehehe"))
        return f"{laugh} {person}"
    
    return get_laugh

laugh_at = make_laugh_at_func("Mindy")
print(laugh_at())


"""
although the execution of make_laugh_at_func() was finished but get_laugh() 
   still remembers the 'person' attribute of its outer scope.  
   This technique by which some data(person) gets attached to the code
   is called closure.
"""

# del make_laugh_at_func
#make_laugh_at_func("mindy")
print(laugh_at())      #although make_laugh_at_func() is deleted. but laugh_at() 
                       #remembers "mindy" from its outer scope.         
 


### python closures ###################################

print(laugh_at.__closure__)                     # closures of this func
print(laugh_at.__closure__[0].cell_contents)    # data thats remembered                                        









### Decorators #####################################################
""" 
Decorators takes in a function, adds some functionality and returns it.
Decorators are example of higher order functions
Decorators have their own syntax, using '@' (syntactic sugar)
"""

## without decorator ----------------------------------

def make_pretty(func):        # Here make_pretty() decorated(added functionality) ordinary() function .
    def  inner():
        print("I got decorated")
        func()
    return inner

def ordinary():
    print("I am ordinary")

ordinary = make_pretty(ordinary)
ordinary()


## with decorator  ---------------------------------------


def make_pretty(func):        # Here make_pretty() decorated(added functionality) ordinary() function .
    def  inner():
        print("I got decorated")
        func()
    return inner

"""
@decorator_name:    
def function_to_be_decorated():
    pass

equivalent to function_to_be_decorated = decorator_name(function_to_be_decorated).

Now if we call ordinary() then actually make_pretty(ordinary) is called.
"""

@make_pretty                  
def ordinary():
    print("I am ordinary")

ordinary()         #make_pretty(ordinary) is called.


# chaining decorators: multiple decorator
# use *args, **kwargs in case of parameterized decorators

def star(func):
    def inner(*args,**kwargs):               #*args : packing as tuple
        print("*" * 30)
        func(*args,**kwargs)                 #*args : unpacking
        print("*" * 30)
    return inner

def percent(func):
    def inner(*args,**kwargs):
        print("%" * 30)
        func(*args,**kwargs)
        print("%" * 30)
    return inner


@star
@percent
def printer(msg):
    print(msg)

# now printer = star(percent(printer))

printer("hello")





## using wraps(func) to preserve metadata  ------------------------------
"""
when we decorate a function its metadata(__name__,__doc__) gets lost.
    so we use @wraps(decorated_func) inside decorator function to preserve them
"""
from functools import wraps

def log_funtion_data(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        """ I am Wrapper function """
        print(f"you are about to call {fn.__name__}")
        print(f"Here's the documentation: {fn.__doc__}")
        return fn(*args, **kwargs)
    return wrapper

@log_funtion_data
def add(x, y):
    """Adds two number"""
    return x+y

print(add.__doc__)
print(add.__name__)





#### speed test decorator ###################
from time import time
from functools import wraps

def speed_test(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        start_time = time()
        result = fn(*args, **kwargs)
        end_time = time()
        print(f"Time elapsed: {end_time - start_time}")
        return result
    return wrapper

@speed_test
def sum_nums(num):
    return sum(x for x in range(num))
    

print(sum_nums(1000000))





### ensuring no kwargs ###################

def ensure_no_kwargs(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if kwargs:
            raise ValueError("No kwargs allowed!")
        return fn(*args, **kwargs)
    return wrapper

@ensure_no_kwargs
def greet(name):
    print(f"hi there! {name}")

greet("Riyad")
#greet(name = "Riyad")    No **kwargs allowed 




### ensuring first arg is = value  ### decorator with argument(value) ############################
"""
@decorator_with_args(arg)
def func(*args, **kwargs):
    pass

is equivalent to

func = decorator_with_args(arg)(func)

"""

def ensure_first_arg_is(val):   #extra layer to take the decorator argument
                                #ensure_first_arg_is(val)(fn(args, kwargs)). which argument goes to which function?
    def inner(fn):                                   # val -> ensure_first_arg(val)
        @wraps(fn)                                   # fn  -> inner(fn)
        def wrapper(*args, **kwargs):                # *args, **kwargs -> wrapper(*args, **kwargs)
            if args and args[0]!= val:
                return f"First arg needs to be {val}"
            return fn(*args, **kwargs)
        return wrapper
    return inner                   # return of extra layer

@ensure_first_arg_is("burrito")
def fav_foods(*foods):
    print(foods)
 
print(fav_foods("burrito", "ice cream"))
print(fav_foods( "ice cream", "burrito"))



@ensure_first_arg_is(10)
def add_to_ten(num1, num2):
    return num1 + num2

print(add_to_ten(10,12))
print(add_to_ten(12,10))




### enforcing argument types ##############################
def enforce(*types):
    def decorator(fn):
        def new_func(*args, **kwargs):
            newargs = []
            for (a,t) in zip(args, types):
                newargs.append(t(a))
            return fn(*newargs, **kwargs)
        return new_func
    return decorator



@enforce(str, int)
def repeat_msg(msg, times):
    print(msg * times)


repeat_msg("Hello", "5")        




### ensuring int args   ##############################
def only_ints(fn):
    @wraps(fn)
    def inner(*args, **kwargs):
        if any([arg for arg in args if type(arg) != int]):
            return "Please only invoke with integers."
        return fn(*args, **kwargs)
    return inner


### ensure authority     ############################
def ensure_authorized(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if kwargs.get("role") == "admin":
            return fn(*args, **kwargs)
        return "Unauthorized"
    return wrapper





