# bool(True, False)        ex: is_active = True // 'T' or 'F' must be Uppercase
# int
# str  "this is string"

#list [1,3,4]
#dict {"first_name": "omar", "last_name": "riyad"}
#tuple (1,)        tuples are immutable
#set {1,2,3}      sets are unordered and unindexed


print(type("some_string"))   # shows the data type 


##Dynamic Typing : python is highly flexible about reassigning variables to different types
dyn = 8
dyn = False
print(dyn)



##None  means NULL.  'N' must be Uppercase
print(None)
print(type(None))




## Converting data types       converted_data_type(var_name)

decimal = 12.563456
integer = int(decimal) 


my_list = [1,2,3,4]
my_string = str(my_list)
print(my_string)


#exception:
#  chr(n) is not a data type but returns the character that represents the unicode 97
print(chr(97))
# list(), dict(), tuple(), set()  


## rounding  round(thing to round,how many decimal points)

kms = 34.3242424
round(kms, 4)