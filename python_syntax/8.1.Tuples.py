### list uses [] , dictionary uses {}, tuple uses ()
### ordered and immutable: can't be changed once it's defined and faster then list
### generally used as keys(Hashable) in dict as list can't be used as keys(unhashable)


x = ('a', 'b', 'c')
# x[0] = 5               #throws error
print(type(x))

## single item tuples : (4,) : comma to distinguish it from parentheses

##tuples as keys
locations = {
     ('35.6895', '39.6917') : "Tokyo office",
     ('40.7128', '74.0060') : "New York Office"
}

print(locations[('35.6895', '39.6917')])



## dict.items() returns tuple
dict = {
    'name': None,
    'game': 'fun'
}
print(dict.items())     

 

##### Tuple methods ###################
## count()
## index()   #returns first matching element's index

nums = (1,2,3,( 4,5,6),7,8,9)         #nested tuples
print(nums)
print(nums[3][2])

## typecast into tuple
t = tuple(range(6))
