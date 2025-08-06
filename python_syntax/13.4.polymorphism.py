### polymorphism ##########################33333
""" 
An object can take poly(many)    morph(form).

1) The same method works in different way depending on which class calls it:
        Cat.speak()    #meow
        Dog.speak()    #woof
        Human.speak()  #dude

2) The same operation works in different way depending on the type of objects its working with:
        sample_list = [1,2,4]
        sample_tuple = (1,2,3)
        sample_string = "awesome"

        len(sample_list)
        len(sample_tuple)
        len(sample_string)

"""

# 1) A method in base class will be overriden by subclass.
#        Each subclass will have different implementation of the method.
#        If the method isn't implemented in subclass, then the version of 
#        parent class is called(which throws error)
#    works like java interface

class Animal:
    def speak(self):
        raise NotImplementedError("Subclass needs to implement this method")
        #if any class inherits the animal class then the class must implement(override)
        #   speak method else it'll throw error. 
        #   Just like java Interface
    
class Dog(Animal):
    def speak(self):
        return "woof!"

class Cat(Animal):
    def speak(self):
        return "meow!"



# 2)

sample_list = [1,2,4]
sample_tuple = (1,2,3)
sample_string = "awesome"

len(sample_list)
len(sample_tuple)
len(sample_string)





####  __Dunder__ methods uses polymorphism 
"""  __add__
8+2 and "8" + "2" works different.

The '+' operator is shorthand for a special method called __add__() that gets
    called on the first operand.      
If the first(left) operand is int, __add__() does mathematical addition.
    If it's a string, it does concatenation.
"""

""" __init__"""     
""" __len__ 
When we call len(ob) it automatically calls the builtin __len__(ob)


"""
""" __repr__"""





### Exercise #########################
class Human:
    def __init__(self, first, last , age):
        self.first = first
        self.last = last
        self.age = age
    
    def __repr__(self):
        return f"Human named {self.first} {self.last} aged {self.age}"

    def __len__(self):
        return self.age

    def __add__(self, other):
        if isinstance(other, Human):
            return Human(first = "Newborn", last = self.last, age = 0)
        return "You can't add that!"
    def __mul__(self, other):
        if isinstance(other , int):
            return [self for i in  range(other)]    #from copy import copy
                                                    #   [copy(self) for i in  range(other)] to clone self instead of referencing it.
        return "You can't add that!"
            

j = Human("Jenny" , "Larson", 47)
k = Human("Kevin", "Jones", 49)  
print(len(j))

print(j+k)     # __add__: j calls __add__ method and passes parameter k
print(j+2)
print(j*k)
print(j*2)
print(j*'a')
#print(2*j)    # error

triplets = j*3
triplets[1].first = "Jessica"     #all the indices of triplets are same object. 
                                  #    They aren't cloned bcs self in list comprehension 
                                  #    is a reference to the same object.
                                  #    So changing the 2nd index changed all of them. 
print(triplets) 
