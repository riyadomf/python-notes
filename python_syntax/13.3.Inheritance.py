#### Inheritance ################################
"""
Ability to define a class which inherits from another class ( parent class ).

"""

class Animal:                                  #parent class
    cool = True
    def make_sound(self, sound):
        print(f"this animal says {sound}")
    
class Cat(Animal):        #passed parent class as parameter.so Cat class inherits Animal class
    pass


a = Cat()
print(a.cool)
print(Cat.cool)
a.make_sound("meow")

print(isinstance(a, Cat))
print(isinstance(a, Animal))


#### issubclass(child, parent)     : returns True if "child" is a subclass of "parent"
print(issubclass(Cat, Animal))



#### Properties ##################################  simplified version of getters and setters
class Human:
    def __init__(self, first, last, age):
        self.first = first
        self.last = last
        if age>0:
            self._age = age             #age is set to private so that it can't be altered
        else:
            raise ValueError("age can't be negative")
    
    #_age is private. so to get and set age, we could use getter and setter methods. 
    # But there's a better way -> properties
    
    @property
    def age(self):              #age is a method but we can use this as attribute. ex(a.age)
        return self._age
    @age.setter                 #method_name.setter
    def age(self, value):       #a.age = 20 does the work of a._age = 20
        if value>0:
            self._age = value           
        else:
            raise ValueError("age can't be negative!")
    

    @property
    def full_name(self):
        return f"{self.first} {self.last}"
    @full_name.setter
    def full_name(self, name):
        self.first, self.last = name.split(" ")

    

jane = Human("Jane", "Gudal", 9)
print(jane.age)                 # age() is a method(property).But it doesn't need bracket 
jane.age = 20                   # age() is a method(property setter).But it doesn't need bracket and parameter
print(jane.age)
#jane.age = -100


jane.full_name = "Omar Faruqe"
print(jane.full_name)
print(jane.__dict__)







#### super()  ##################### super() refers to the immediate parent class

class Animal:                             
    def __init__(self, name, species):
        self.name = name
        self.species = species

    def make_sound(self, sound):
        print(f"this animal says {sound}")
    
    def __repr__(self):
        return f"{self.name} is a {self.species}."    


class Cat(Animal):       
    def __init__(self, name, breed, toy):
        super().__init__(name, species = "cat")
        self.breed = breed
        self.toy = toy

    def play(self):
        print(f"{self.name} plays with {self.toy}!")

bulu = Cat("Bulu", "Persian", "chicks")
print(bulu.__dict__)
bulu.play()





#### inheritance example ###################################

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


class Moderator(User):
    total_mods = 0
    def __init__(self, first, last, age, community):
        super().__init__(first, last, age)
        self.community = community    
        Moderator.total_mods+= 1

    @classmethod
    def display_active_mods(cls):            
        return f"There are currently {cls.total_mods} active mods"
        
    def remove_post(self):
        return f"{self.full_name} removed a post from {self.community} community"



print(User.display_active_users())
user1 = User("riyad","shaheb", 22)
user1 = User("riyad","shaheb", 22)

print(User.display_active_users())
print(Moderator.display_active_mods())
jasmine = Moderator("Jasmine", "Connely", 61, "Piano")
print(jasmine.full_name())
print(jasmine.community)

print(User.display_active_users())
print(Moderator.display_active_mods())





####  Multiple inheritance  #############################

class Aquatic:
    def __init__(self, name):
        self.name = name

    def swim(self):
        return f"{self.name} is swimming"
    
    def greet(self):
        return f"I'm {self.name} of the sea!"
    
class Ambulatory:
    def __init__(self, name):
        self.name = name
    
    def walk(self):
        return f"{self.name} is walking"
    
    def greet(self):
        return f"I'm {self.name} of the land!"

class Penguin( Ambulatory, Aquatic):
    def __init__(self, name):
        super().__init__(name)        #It will run the __init__ of Ambulatory as it's leftmost
                                      # bcs in same level it goes from left to right

        #Aquatic.__init__(self,name)  #Aquatic __init__ manually run korte chaile self pass korte hobe
#if multiple inheritance is used then super shouldn't be used to reduce ambiguity


jaws = Aquatic("Jaws")
lassie = Ambulatory("Lassie")
captain_cook = Penguin("Captain Cook")

print(captain_cook.swim())
print(captain_cook.walk())
print(captain_cook.greet())      # greet() of Ambulatory is called





####  Method resolution order ##################################33
"""
whenever a class is created, python sets a Method Resolution Order (MRO) for that class
    which is the order in which python will look for attributes/methods
    on instances of that class

cls.__mro__ attribute
cls.mro() method
builtin help(cls) method
"""

# print(Penguin.__mro__)     #clsname.__mro__    
# print(Penguin.mro())       
# print(help(Penguin))

#mro : Penguin , Ambulatory, Aquatic, object    . In same level it goes from left to right



"""
We could extend the builtin function to add extra functionality
"""



#### Exercise #############################

class Mother:
    def __init__(self):
        self.eye_color = "brown"
        self.hair_color = "dark brown"
        self.hair_type = "curly"
    def eyeg(self):
        return self.eye_color


class Father:
    def __init__(self):
        self.eye_color = "blue"
        self.hair_color = "blond"
        self.hair_type = "straight"

class Child(Mother, Father):
    pass    

picchi = Child()
print(picchi.eye_color)         #eye_color is "brown" bcs python will first look in mother
                                #    for this attribute. Then father ifn't found
                                  


