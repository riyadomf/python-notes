import json

####### json.dumps() formats a python object as a string of json

j = json.dumps(['foo', {"bar": ("baz", None, 1.0, 2)}])  #j is a string of json 
print(j)           

# No tuple, (None into Null) in json.



#######json.dumps()
"""
we could dump data into json format but only 
    builtin functions(list, dict, no custom class)
"""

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

j = json.dumps(bulu.__dict__)
print(j)





###### jsonpickle ##################################
"""
We could use jsonpickle module to encode custom class by
jsonpickle.encode() and decode it by jsonpickle.decode()

pickle is only python specific and we can't understand dumped data
    but jsonpickle isn't pythn specific and we can understand encoded data.

"""
import jsonpickle

frozen = jsonpickle.encode(bulu)
print(frozen)
unfrozen = jsonpickle.decode(frozen)
print(unfrozen)               #unfrozen is a copy of bulu object