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
rusty = Cat("rusty", "Persian", "pc")

### pickling ################################## python specific
"""
pickling: save(dump) the state of objects(bulu) in a pickle file as a byte stream
          and we could use it later by unpickle(load).

When we unpickle the data, the python code(animal class, cat class) will run too.

When we write the pickle file(dump), we use "wb" . bcs its converted into binary(beat stream)
When we load the pickle file we use "rb" 


"""
import pickle


##pickle - dump((object1, object2, object3,.......),    file)

with open("16.3.pets.pickle", "wb") as file:
    pickle.dump((bulu,rusty), file)


##pickle - load(file) : every object we passed will comeback as a single tuple.
with open("16.3.pets.pickle", "rb") as file:
    zombie_bulu, zombie_rusty = pickle.load(file)
    print(zombie_bulu)
    print(zombie_rusty)
    zombie_bulu.play()
    zombie_rusty.play()
