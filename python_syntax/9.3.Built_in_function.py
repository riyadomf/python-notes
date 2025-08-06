###       all(iterable)       #############
""" Returns true if all elements of the iterable are truthy(or the iterable is empty) """
all([0,34,3,5])     #false
print(all([char for char in 'eio' if char in 'aeiou']))    # true  ['e', 'i' , 'o']


people = [ 'Charlie' , 'Casey', 'Cody', 'Carly', 'Cristina']
print(all([name[0] == 'C' for name in people]))
 
 


###       any(iterable)      ###################
""" Returns true if any element of the iterable is truthy . If the iterable is empty, return false. """
any([0, 2 ,4])     #true
nums = [ 2,6,7,10]
all([num%2!=0 for num in nums ]) 



### Generator expressions #######################
"""1st bracket instead of 3rd bracket.
   lighter version of list. saves memory.
   Basically, use a generator expression if all you're doing is iterating once. 
         If you want to store and use the generated results, then you're probably better off
         with a list comprehension.
"""
print((num%2!=0 for num in nums ))  ## generator expression
   

### generator expression takes less space proof by sys.getsizeof()
import sys
list_comp = sys.getsizeof([x*10 for x in range(1000)])
gen_exp = sys.getsizeof(x*10 for x in range(1000) )

print(list_comp)
print(gen_exp)





############## sorted(iterable, key, reverse)   sort is a in-place list method , sorted is built-in function ####################
""" returns a new sorted list from the iterable and Doesn't modify the iterable.
    sorted(iterable, key = lambda): iterates through each element and sorts based on the lambda"""

# Ascending by-default
nums = [3,4,2,67,2,7]
print(sorted(nums))   #returns a new sorted list
print(nums)           #Doesn't modify the iterable.



# Descending             sorted(nums, reverse = True)
print(sorted(nums, reverse = True)) 

print(sorted((2,1,34,56,5), reverse = True))      #tuple sort




# dict list  sorted(users, key = attribute)     #generally lambda is used as an attribute
users = [
	{"username": "samuel", "tweets": ["I love cake", "I love pie", "hello world!"]},
	{"username": "katie", "tweets": ["I love my cat"]},
	{"username": "jeff", "tweets": [], "color": "purple"},
	{"username": "bob123", "tweets": [], "num": 10, "color": "teal"},
	{"username": "doggo_luvr", "tweets": ["dogs are the best", "I'm hungry"]},
	{"username": "guitar_gal", "tweets": []}
]

sorted_dict_list = sorted(users, key = len)    #key = sort on what attribute?
                                               #iterates through users and compares their len 

sorted_dict_list = sorted(users, key = lambda user: user["username"], reverse = True)   
print(sorted_dict_list)                        #iterates through users where each dict is named 'user' 
                                                  #and compares their username     




songs = [
	{"title": "happy birthday", "playcount": 1},
	{"title": "Survive", "playcount": 6},
	{"title": "YMCA", "playcount": 99},
	{"title": "Toxic", "playcount": 31}
]

print(sorted(songs,key = lambda s : s["playcount"] , reverse = True))
                                               #iterates through songs where each dict is named 's'
                                                 #and compares s['playcount'] and 
                                                  # reverses it into descending order 


print(sorted.__doc__)




### max(iterable , *default ='what should be returned if iterable is empty', *key ='max of what')

## max(a,b,c,d) or max(iterable) ######   min(a,b,c,d) or min(iterable)
""" Returns the largest item in an iterable or the largest of two or more arguments
    max(iterable, key = lambda): iterates through each element and finds max based on the lambda"""

print(max([1,4,2,5]))
print(max('awesome')) #w
print(max({1: 'a', 3: 'c', 2: 'b'}))


#print(max.__doc__)


# longest name
names = ['Arya', 'Samon', 'Dora', 'Tim', 'Ollivander']
print(max(names, key = lambda x : len(x)))



# most played song

songs = [
	{"title": "happy birthday", "playcount": 1},
	{"title": "Survive", "playcount": 6},
	{"title": "YMCA", "playcount": 99},
	{"title": "Toxic", "playcount": 31}
]
msp = max(songs, key = lambda song: song['playcount'])
print(msp)

# title of most played song
 
mspt = max(songs, key = lambda song: song['playcount'])['title']
print(mspt)  




######### reversed(iterable)  #######################  # list.reverse() is a in-place list method .   reversed(iterator) is a built-in function
""" Returns a reversed iterator object of the given iterable.
    Iterable object can't be printed and can be iterated only once. """

for char in reversed('hello word'):
    print(char)





########## len(iterable)    ##########################
print(len([3,6,'q',6]))    # len() calls the __len__ method of class 


############# math ####################################

#### abs(num)                     ### math.fabs()   

#### sum(iterable, *startsum)   #sum = total + startsum(sum and startsum is by-default 0)    ### math.fsum()

#### round(num, ndigit)       
""" Returns num rounded to ndigit after decimal point. 
    If no ndigit given then rounds to nearest int"""

print(round(12.5))








### zip #################################
""" multiple iterables are given.
    Returns an iterator object of tuples: (1st[i], 2nd[i],......).
    The iterator stops when the shortest input iterable ended. """

num1 = [1,2,3]
num2 = [ 4,5,6]
first_zip = zip(num1, num2)
#print(list(first_zip))
print(dict(first_zip))

print(list(zip([1,2],[3,5,5,63,2])))     

words = [ "hello", 'pilo', 'khelo']
zippy = list(zip(words, num1, num2))
print(zippy)



## use of zip
#
five_by_two = [ (0,1), (1,2), (2,3),(4,5)]
print(list(zip(*five_by_two)))            #unpacking


# combine(dict) student name with max number in exam
midterms = [80, 91, 78]
finals = [98, 89, 53]
students  = [ 'dan', 'ang', 'kate']



final_grades = zip(students, [max(num) for num in zip(midterms, finals)])
print(dict(final_grades))


final_grades = {pair[0]: max(pair[1], pair[2]) for pair in  zip(students, midterms, finals)}
print(final_grades)


final_grades = zip(
                   students,
                   map(
                       lambda pair : max(pair), 
                       zip(midterms, finals)
                   )                                 #like 1st one but using map and lambda instead of for loop
)
print(dict(final_grades))

  









################ Exercise ############################
#sum_even_value

def sum_even_value(*args):
    return sum(arg for arg in args if arg%2==0) 

print(sum_even_value(4,45,2,5,48))


# interleaving string 
# input: 'hi', 'no'   . output: 'hnio'

def interleaving(str1, str2):
    return ''.join("".join(t) for t in zip(str1, str2)) 

print(interleaving('hi', 'no'))

