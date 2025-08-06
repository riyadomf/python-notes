
nested_list = [[1,2,3], [4,5,6], [7,8,9]]

ns = nested_list[0][1]

ns = nested_list[1][-1]
print(ns)



## iterating through nested list

for l in nested_list:           #here l is a list(iterable_object)
    for val in l:
        print(val)



#nested list comprehension
 
[[print(val) for val in l] for l in nested_list]    #only print, no new list is created. 


#creating nested list by list comprehension 

newlist = [[num for num in range(1,4)] for val in range(1,4)]
print(newlist)

newlist = [['O' if num%2==0 else 'X' for num in range(1,4)] for val in range(1,4)]
print(newlist)




newlist = [[num for num in range(10)] for val in range(10)]
print(newlist)