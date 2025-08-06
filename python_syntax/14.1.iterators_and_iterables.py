"""
iterable: An object which returns an iterator when iter() is called on it.
              list, dict, str these are iterable. 

iterator: An object that can be directly iterated upon by next(). An object which returns data,  
    one element at a time when next() is called on it. 
    for loop iterates over iterator.

next(it): when next() is called on an iterator, the iterator returns the next item 
              from the iterator position. 
              It keeps doing so until it raises a StopIteration error.
        
"Hello" is an iterable and iter("Hello") returns an iterator.
list, dict , str these are iterable and we can't directly iterate over them
    but for loop calls iter() on the iterables and that returns an iterator
    on which it iterates over by next()

"""

#

name = "Oprah"       # iterable
#next(name)          # error bcs name is not an iterator
it = iter(name)      # converting name as an iterator
print(next(it))
print(next(it))


for char in it:     #iterator starts iterating from previous position. not from start
    print(char)

#print(next(it))     #StopIteration error . bcs each element is iterated

for char in "Oprah":  
    print(char)       #for loop calls iter("Oprah") and gets an iterator(it)
                      #   then it uses next(it) to go through each item on iterator.

#

nums = [1,2,3,4,5]
it = iter(nums)
print(next(it))
print(next(it))




###  custom for loop  ################################

def my_for(iterable, func):
    iterator = iter(iterable)
    while True:
        try:
            thing = next(iterator)
        except StopIteration:
            break
        else:
            func(thing)

def square(x):
    print(x*x)

my_for("hello world", print)
my_for([1,2,3,4], square)




###  custom iterator ####################################


class Counter:
    def __init__(self, low, high):
        self.current = low
        self.high = high
    
    def __iter__(self):      
        return self  
    
    def __next__(self):
        if self.current < self.high:
            num = self.current
            self.current+=1
            return num
        raise StopIteration



for x in Counter(0, 10):    #for loop automatically calls overrided __iter__ method
                            #    of Counter(0,10) instance.
                            #    If it returns an iterator then for loop iterates over it
                            #    otherwise next() is called continuosly
                            #    until StopIteration error raises. 

    print(x)


 


