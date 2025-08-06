###################  dict  ###########################
# are like c++ map . keys are mostly int or string. values can be anything
# no specific order is guaranteed inside a dict unlike list as index key can be anything
# [] on list and {} on dict

##1st way to create dict
student = {
    "name": "Riyad",
    "course": "Python" 
}



##2nd way to create dict       dict(key = "value")  #quotation around key string is not needed in this method and ':' er bodle '='

student = dict(name =  "Riyad", course = "Python")


## dict access, update      dict_name["key"]#################

# student["course"] = "zz"
# print(student["course"])
#print(f"{student['name']} is studying {student['course']} " )


## len(dict) = number of key-value pair


###### iterating in dict #############################
##  dict_name.values()           #for iterating through values

# print(student.keys(), student.values())
# for v in student.values():
#     print(v)

## dict_name.keys()             #for iterating through keys

# for k in student.keys():
#     print(k)

## dict_name.items()              #for iterating through keys and values

# print(student.items())
# for k,v in student.items():        #1st variable is assigned key and 2nd one is value
#     print(f"key is {k} and value is {v}.")




### checking if the dict contains a particular key/value
# "course" in student              #checks key. student.keys() not needed bcs it by default searches for keys
# "python" in student.values()     #checks value

# if "course" in student:
#     print(student["course"])  
#                                #checks if that key is available then prints the value
#                                #handles the "key unavailable" error





### dict methods ####################################

##clear()

# d = dict(a = 1, b = 2, c = 3)
# print(d)
# d.clear()


#copy()

d = student.copy()
print(d)
# d == student      : True
# d is student      : False



## {}.fromkeys(iterable_collection, value )  
# called on empty dictionary  ex: {}, dict
# it'll go through iterable_collection and assign each one with "value" 
# usually used to create dictionary with default value

print({}.fromkeys(["email"], "unknown"))  #will iterate through the list and assign "unknown" 
print({}.fromkeys("email", "unknown"))    #will iterate through the string and assign "unknown"
new_user = {}.fromkeys(['name', 'score', 'email','bio'], "unknown")
print(new_user)



## dict_name.get(key)     
# takes a key and returns its value. returns none if the key doesn't exist
# works like dict_name[key] but handles key unavailable error automatically

#print(d[not_key]) throws error
print(d.get(not_key))

## dict_name(key, value) 
# if the key isn't found in dict then returns value instead of returning None


def speak(animal='dog'):
    noises = {'pig':'oink', 'duck':'quack', 'cat':'meow', 'dog':'woof'}
    return noises.get(animal, '?')
print(speak("dfdf"))


## pop("key")   
# removes the key-value pair of the given key
# returns the value that was removed
# if the key doesn't exist then throws error
# key must be given bcs there's no order in dict so by default last value dlt can't happen

d = dict(a = 1, b = 2 , c = 3)
print(d.pop('b'))


## popitem()    removes a random key in a dict





## dict1.update(dict2) 
# update keys and values with another set of key-value pairs
# appends the key-value if it's new
# overwrite if already exists
# but doesn't delete

first = dict(a = 1, b = 2 , c = 3)
second = {}

second.update(first)
print(second)
second["b"] = "overwrite test"
second.update(first)    # key-value that already exists gets overwritten
print(second)



##################### dict from list of pairs ###########
##
person = [["name", "Jared"], ["job", "Musician"], ["city", "Bern"]]
answer = {k:v for k,v in person}

## easy
person = [["name", "Jared"], ["job", "Musician"], ["city", "Bern"]]
answer = dict(person)

print(answer)

