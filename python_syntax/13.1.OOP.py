####### Object oriented programming ####################
""" oop is just about representing things or process (that exist in the real word)
    as class or object """ 




#Encapsulation 
""" 
The grouping of public and private attributes and methods into a class
    making abstraction possible. 
    private: _varname

python doesn't support public/ private attribute and methods .
But Underscore(_) before a attribute makes it clear to other developer that 
    it should only be used inside of a given class even though it's accessible from other class. 
"""

#Abstraction
""" 
exposing only relevant data in a class interface.
    Hiding private attributes and methods(whats happening behind the scenes) from users.
"""




####### Creating classes and instances #######################
""" 
Classes should be named in camelcase and first letter 
    should be capital (not applicable for buit-in class)
class user:
    pass                  #empty code is not allowed so pass keyword is used as placeholder
"""


# __init__  : constructor . __init(self) .
""" 
Gets called automatically every time an instance of the class is created
'Self' refers to the current class instance. 
Self must always be the first parameter to __init__ and any methods and properties on class instances.
"""

class User:
    def __init__(self, first, last, age):               # self : this
        self.first = first
        self.last = last
        self.age = age

user1 = User("riyad","shaheb", 22)
user2 = User("omar", "faruqe", 21)
user3 = User("hasan", "minhaj", 35)

print(f"{user1.first} {user1.last} is {user1.age} years old.")
print(f"{user2.first} {user2.last} is {user2.age} years old.")
print(f"{user3.first} {user3.last} is {user3.age} years old.")



## object.__dict__        : returns the object as dict
## isinstance(ob, cls)    : returns True if ob is an instance of cls
## issubclass(child, parent)     : returns True if "child" is a subclass of "parent"


prit(isinstance(user1, object))        #every python object is an instance of base object class

# Underscores, Dunder methods, Name Mangling..........
"""
_name      : private attribute/methods. Should not be used outside the particular class.
__name     : name mangling happens and turns the attribute __name into _className__name . 
                It's sole purpose is to make this method particular to the 
                class(person in this case) .So that if the class(person) is inherited 
                it still remains unique. 
                example: _class1__name, _InheritedFromClass1__name
__name__() : dunder methods are built-in methods

"""

class person:
    def __init__(self):
        self.name = "Riyad"
        self._secret = "Hi!"
        self.__msg = "name mangling"
 
p = person()
print(p.name)
print(p._secret)
# print(p.msg)      # msg mangles into _person__msg   
print(p._person__msg)
 



### instance attribute and method #######################################

class User:
    def __init__(self, first, last, age):              
        self.first = first
        self.last = last
        self.age = age

    def full_name(self):
        return f"{self.first} {self.last}"
    def likes(self, thing):
        return f"{self.first} likes {thing}"
     
user1 = User("riyad","shaheb", 22)
user2 = User("omar", "faruqe", 21)
print(user2.full_name())
print(user1.likes("banana"))





#### class attribute and method #############################
"""class attribute:
we can also define attributes directly on a class that are shared by all instances
    of a class and the class itself.
Instance method er scope er baire kono attribute assign korlei sheta class attribute hobe
Same as static variable in java.
Can be accessed by  class_name.name and also by instance_name.name
  
    
"""

class User:
    active_users = 0           
    def __init__(self, first, last, age):              
        self.first = first
        self.last = last
        self.age = age
        User.active_users+=1

    def log_out(self):
        User.active_users-=1
        return f"{self.first} has logged out" 

    def full_name(self):
        return f"{self.first} {self.last}"
    def likes(self, thing):
        return f"{self.first} likes {thing}"


print(User.active_users)
user1 = User("riyad","shaheb", 22)
user2 = User("omar", "faruqe", 21)
print(User.active_users)

print(user1.log_out())
print(User.active_users)



#

class Pet:
    allowed = ["cat", "dog", "fish", "bird"]     # class attribute.
    def __init__(self, name, species):
        if species not in Pet.allowed:
            raise ValueError(f"You can't have a {species} Pet")    
        self.name = name
        self.species = species
    
    def set_species(self, species):
        if species not in Pet.allowed:
            raise ValueError(f"You can't have a {species} Pet")
        self.species = species


cat = Pet("Tommy", "cat")
dog = Pet("Barky", "dog")
#tiger = Pet("Tulu", "tiger")            #throws  ValueError
cat.set_species("fish")
print(cat.species)
#cat.set_species("tiger")                #throws ValuError


Pet.allowed.append("tiger")
print(Pet.allowed)

cat.set_species("tiger")                  # doesn't throw error bcs Pet.allowed now contains "tiger"
print(cat.species)



print(id(cat.allowed))      # id is assigned by python. 
print(id(dog.allowed)) 





""" Class method:
class methods are methods(with the @classmethod decorator) 
    that are not concerned with instances, but the class itself
"""

class User:
    active_users = 0           
    
    @classmethod
    def display_active_users(cls):             #In classmethod, cls is used instead of self bcs the class is passed as parameter not the instance.
        return f"There are currently {cls.active_users} active users"

    def __init__(self, first, last, age):              
        self.first = first
        self.last = last
        self.age = age
        User.active_users+=1

    def log_out(self):
        User.active_users-=1
        return f"{self.first} has logged out" 

    def full_name(self):
        return f"{self.first} {self.last}"
    def likes(self, thing):
        return f"{self.first} likes {thing}"
    
    


print(User.display_active_users())
user1 = User("riyad","shaheb", 22)
user2 = User("omar", "faruqe", 21)
print(User.display_active_users())

print(user1.log_out())
print(User.display_active_users())
  




# realictic use of class method
# a csv string wil be passed as parameter and the class method should convert it into dict 

class User:
    active_users = 0           
    
    @classmethod
    def display_active_users(cls):            
        return f"There are currently {cls.active_users} active users"
    
    @classmethod                        #advanced class method
    def from_string(cls, data_str):
        first, last, age = data_str.split(",")
        return cls(first, last, int(age))    #this will make a new instance. bcs it means User("Jon", "stones", 63)


    def __init__(self, first, last, age):              
        self.first = first
        self.last = last
        self.age = age
        User.active_users+=1

    def log_out(self):
        User.active_users-=1
        return f"{self.first} has logged out" 

    def full_name(self):
        return f"{self.first} {self.last}"
    def likes(self, thing):
        return f"{self.first} likes {thing}"
    
    


tom  = User.from_string("Tom, Jones, 89")   #we give csv as parameter. But it's converted through @classmethod
print(tom.first)
print(tom.full_name())
print(tom.age)









###    __repr__ ################################ works like to_string() of java
""" 
__repr__ is one of several ways to provide a nicer string represantion 
    when printing an onject
It's a built-in method which we have to override.
Then the object_name is replaced by object_name.__repr__()  
"""


class User:
    active_users = 0           
    
    @classmethod
    def display_active_users(cls):            
        return f"There are currently {cls.active_users} active users"
    
    @classmethod                        #advanced class method
    def from_string(cls, data_str):
        first, last, age = data_str.split(",")
        return cls(first, last, int(age))    #this will make a new user. bcs it means User("Jon", "stones", 63)


    def __init__(self, first, last, age):              
        self.first = first
        self.last = last
        self.age = age
        User.active_users+=1
    
    def __repr__(self):                      # does the work of to_string() in java
        return f"{self.first} is {self.age}."
    def log_out(self):
        User.active_users-=1
        return f"{self.first} has logged out" 

    def full_name(self):
        return f"{self.first} {self.last}"
    def likes(self, thing):
        return f"{self.first} likes {thing}"
    
    
tom  = User.from_string("Tom, Jones, 89") 
print(tom)         #tom is replaced by tom.__repr__()

user1 = User("riyad","shaheb", 22)
print(user1)