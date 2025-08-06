

###we take a list . Generate another modified list based upon the first list 
# [expression for item in iterable_object]

# list from list
nums = [1, 2, 3]
newlist = [x*x for x in nums]
print(newlist)


newlist = []              ## can be done with loops. but list_comprehension is easy
for i in nums:
    newlist.append(i*i)
print(newlist)





# list from string   

name = 'riyad'

newlist = [i.upper() for i in name]
print(newlist)



##  capitalizing first letter of every words of list . .   

friends = ["ashley", "butcher", "qtpie"]
newlist = [word[0].upper() + word[1:] for word in friends]

print(newlist)





##  list from range

newlist = [i*10 for i in range(1,6)]
print(newlist)


###  converting data types of a list
numbers = [1, 2, 3, 4, 5]        # convert every int of this list into string 
newlist = [str(number) for number in numbers]
print(newlist)





###  list comprehension with conditional logic #################

## only 'if'
      # [expression for item in iterable_object if condition]     

## if-else 
      # [expression if condition else expression for item in iterable_object]


numbers = [1, 2, 3, 4, 5, 6]
newlist  = [num for num in numbers if num%2==0]
print(newlist)

newlist = [num*2 if num%2==0 else num/2 for num in numbers]
print(newlist)


with_vowels = "This is so much fun!"
newlist = "".join([char for char in with_vowels if char not in 'aeiou'])
print(newlist)







#### nested_list comprehension    ###########3
nested_list = [[1,2,3], [4,5,6], [7,8,9]]

[[print(val) for val in l] for l in nested_list]
