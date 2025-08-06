## group of unique , unordered data
## can't be accessed by index bcs unordered
## {} is used like dict and value assigning is like list.

a = {1,2,3,4}
# print(a[3]) throws error


## Turning lists into set by set() . Just like dict(), list(), tuple, str()
a = { 2, 3,4 , 2 ,3,3,5,6,2,6,7,1, 'b', 'a'}
s = set(a)
print(s)


## looping through a set
for i in s:
    print(i)

## checking if a given element is in a set
print(4 in s)

##
list(set(a))


### set methods ###############################

## add(x)               #adds x in the set
s = set([1,2,4])
s.add(3)
print(s)


## remove(x)           #removes x from the set. Throws error if x is not found
s.remove(3)
print(s)

## discard(x)          #removes x from set like remove() but handles error if x is not found
s.discard(3)

## copy()               # copies the set
another_s = s.copy()
print(s is another_s)  

## clear() 





#### set maths ###############    ### set operators only work between sets
#union  (|)
num1 = {1,2,3,4,5}
num2 = {3,4,5,6,7}
print(num1 | num2)

#Intersection (&)
num1 & num2

#xor  (^)
num1 ^ num2



##### set comprehension ################## returns set

{x**2 for x in range(10)}       # no colon differentiates it from dict

print({char.upper() for char in 'hello'})

## exercise
string = "sequoia"
def are_all_vowels_in_string(string):
    return len({char for char in string if char in 'aeiou'}) == 5

print(are_all_vowels_in_string(string))
