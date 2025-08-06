
### Generator ##########################################

"""
Generators are iterators
Generators can be created with generator functions and generator expressions
Generator functions use the yield keyword instead of return, 
    can yield multiple times,
    when invoked, returns a generator.
If we need all the values at once we need list,
    but if we need each value one at a time then we need generators 
"""

#
"""
generator function : returns a generator object which has builtin __next__() method.
                      yield holds one value at a time until __next__() is called by for loop 
                      or by us.
                      If for loop is used, it automatically catches StopIteration and breaks
                            out of the loop.
"""
def count_up_to(max):
    count = 1
    while count <= max:
        yield count              #stays here until __next__() is called 
        count+=1

counter = count_up_to(10)
print(counter)
print(next(counter))              #getting one value at a time
print(next(counter))

for num in counter:               #getting rest of the values
    print(num)




# Beat making generator

def current_beat():
    nums = (1,2,3,4)
    i = 0
    while True:
        if i>=len(nums):
            i = 0
        yield nums[i]
        i += 1

counter = current_beat()
print(next(counter))


#song generator
def make_song(verses=99, beverage="soda"):
    for num in range(verses, -1, -1):
        if num > 1:
            yield "{} bottles of {} on the wall.".format(num, beverage)
        elif num == 1:
            yield "Only 1 bottle of {} left!".format(beverage)
        else:
            yield "No more {}!".format(beverage)

# print(next(make_song()))
for n in make_song():
    print(n)







#####  Testing memory usage with generator

def fib_list(max):
    nums = []
    a,b = 0,1
    while len(nums) < max:
        nums.append(b)
        a,b = b, a+b
    return nums

def fib_gen(max):
    x,y = 0,1
    count = 0
    while count<max:
        x,y = y, x+y
        yield x
        count += 1


for n in fib_list(10):
    print(n)

for n in fib_gen(10):        #not storing in list. so it's memory efficient.
    print(n)




## getting multiples

def get_multiples(num=1, count=10):
    next_num = num
    while count > 0:
        yield next_num
        count -= 1
        next_num += num

for i in get_multiples(2):
    print(i)







############ Generator expression ##########################
""" 
looks like list comprehension but uses () .
"""

def nums():
    for num in range(1,10):
        yield num

g = nums()

#using generator expression 

g = (num for num in range(1,10))
print(next(g))





# time in sum() for list vs generator expression
import time
gen_start_time = time.time()
print(sum(n for n in range(10000000)))
gen_time = time.time() - gen_start_time

list_start_time = time.time()
print(sum([n for n in range(10000000)]))
list_time = time.time() - list_start_time


print(f"gen took {gen_time}")
print(f"list took {list_time}")