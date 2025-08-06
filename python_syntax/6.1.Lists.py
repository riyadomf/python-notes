## list_name = [element1, element2,..]    starts at 0th index   ##################
demo_list = ["a", 1, 45, True, 6.777]

print(demo_list)


## len(demo_list)  ####################

print(len(demo_list))

## list(range(1,10)) ##################  converts range of numbers into list

rtolist = list(range(1,10))
print(rtolist)



## Access list     starts from 0. negative index counts from backwards starting at -1 
print(demo_list[3])

print(demo_list[-1])



##check if a value is in a list   element in list_name

color = ["purple", "blue", "cyan"]

if "cyan" in color:
    print("you brought the perfect tshirt.")
else:
    print("Buy something other than black.")




## iterating over the lists    ##############3
#for
numbers = [1,3,2,4,6,7]

for i in numbers:            # i as value, index unavailable
    print(i)


#while 
i = 0
while i< len(numbers):       # i as index, index available
    print(numbers[i])
    i+=1


### list can be added by '+' 
print([3,4] + [9,67])



# list method: list.method()

## List methods. specific to list. ##################### 
# function : can be used on its own  # method: attached with an object 
# list_name.method()


# append(value)                  adds 1 value at the end of the list
first_list = [1, 2, 3, 4]
first_list.append(5)
print(first_list)

# extend(list)                 adds a list of values at the end
first_list.extend([6, 7, 8, 9])
print(first_list)


#insert(index, item)                  inserts item at a given index
first_list.insert(5,"Hi")
first_list.insert(len(first_list),"mar geya madarchod")
print(first_list)






# clear()              clears everything
first_list.clear()
print(first_list)


# pop(index), pop()  romoves item of that particular index and
#                    removes last item, if index isn't mentioned.
#                    returns the popped item and
#                    the list shrinks

first_list = [1,3,4,5,5,5,6]
popped = first_list.pop(2)  
print(popped)
print(first_list)



# remove(item)       removes the first instance of item . Throws error if item is not found

first_list.remove(5)
print(first_list)







# index(item)                   returns the index of the first instance of item in the list
# index(item, start)            searching starts from 'start' inclusive
# index(item, start, end)       searching starts from 'start' inclusive and ends at 'end' exclusive


ind = first_list.index(5)
print(ind)

ind = first_list.index(5,3)
print(ind)

ind = first_list.index(5,0,3)      # search 5 from 0 theke 3 er ag porjonto
print(ind)



# count(item)          returns the number of times it appears in the list

cnt = first_list.count(0)
print(cnt)


# reverse()         reverse the elements of the list(in-place)

first_list.reverse()
print(first_list)



# sort()              (in-place) Ascending by default

first_list.sort()
print(first_list)




# string method: string.method()

## joinByString.join(iterable_object)      returns a string where every element of itereble_object is concataneted by joinedByString
#                                         mostly used while converting list into string

words = ["coding", "is", "fun!"]

joined_string = ' '.join(words)         #the list is unchanged.                
print(joined_string)             








## slicing              make new list using the slice of the old list
# some_list[start: end: step]         end is exclusive
# some_list[start:]                '-' means index starts from backwards

# sliced_list = first_list[:]             # first_list[0:len(first_list)]
# print(sliced_list)

# sliced_list = first_list[1:4]
# print(sliced_list)

# sliced_list = first_list[-3:3]
# print(sliced_list)


# sliced_list = first_list[:3]
# print(sliced_list)

# sliced_list = first_list[:-2]          #(-)end index starts from backwards.         
# print(sliced_list)


# sliced_list = first_list[0:4:2]             
# print(sliced_list)

# sliced_list = first_list[::2]             
# print(sliced_list)

# sliced_list = first_list[::-1]          #(-) step iterates in backwards
# print(sliced_list)

# sliced_list = first_list[:1:-1]         # if no start given, python assumes it starts from end as the step is negative
# print(sliced_list)




## Tricks with slices ##########################

#reverse 
string = "meow"
print(string[::-1])


#modifying portions of list

first_list[1:4] = [2,"4",4] 
print(first_list)


color = ["purple", "cyan", "magenta"]     # str object doesn't support assignment
string = color[2][::-1]
print(string)
