#### Lambda ##############################
""" Lambda is a single lined function, has no name . Can be stored on a variable
                                                      and called by the variable
 used when we need to pass a small function to another function and
                             that function will never be used again"""

add_values = lambda x,y : x+y    # lambda "parameter": "return statement"
multiply_values = lambda x,y : x*y

print(add_values(10,9))



########################### built-in functions ##################################

### map ######################################
""" A standard function that accepts at least two arguments; a function(generally lambda) and an iterable.
    Runs the lambda for each value in the iterable and returns a map object which can be converted into 
    another data structure only once.
    Map object can't be printed but can be iterated over """

 
nums = [ 2,4,5,7,6]
doubles = map(lambda x : x*2 ,nums)
print(list(doubles))


people  = ["sunny", "kuddus", "paul"]
upper_people = map(lambda name : name.upper() , people)
print(list(upper_people))
print(list(upper_people))    #map object can be iterated(converted) only once



names = [
    {'first': 'Rusty', 'last' : 'Steele' },
    {'first': 'Colt', 'last' : 'Steele'},
    {'first': 'Blue', 'last' : 'Steele'}
]
first_names = map(lambda x : x['first'] , names)
print(list(first_names))






### filter ########################################
""" almost similar to the map.
    Lambda returns only True or False.
    filter Returns filter object which can be converted into other iterables.
    The filter object contains only the values that return true to the lambda
"""

l = [1,2,4,5]
evens = filter( lambda x : x%2 == 0, l )
print(list(evens))


names = [ 'austin', 'anthony', 'billy']
a_names = filter(lambda n: n[0]=='a', names)
print(list(a_names))


##exercise
names = [ 'Lassie', 'Colt', 'Rusty']

#list comprhension
small = [f"Your instructor is {n}" for n in names if len(n) < 5 ]
print(small)

#map and filter
small = map(lambda name : f"Your instructor is {name}",
        filter(lambda value : len(value)<5, names))   

print(list(small))