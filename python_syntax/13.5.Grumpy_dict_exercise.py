"""
We could extend the builtin function to add extra functionality
"""


class GrumpyDict(dict):
    def __repr__(self):
        print("None of your Business ")
        return super().__repr__()          #it calls builtin dict __repr__ method.
    
    def __missing__(self, key):            #__missing__ builtin method is called(it raises error)  
                                           #    when the key isn't available in dict. so, we override it.
        print(f"You want {key}? Well, it ain't here!")

    def __setitem__(self, key, value):     #__setitem__ builtin method is called when we assign value  in dict
        print("You want to change dictionary?")
        print("Okay fine....")
        super().__setitem__(key, value)

    def __contains__(self, item):          # called when there is "value in iterable" statement
        print("No it ain't here!")
        return False

data = GrumpyDict({"first": "Tom", "animal": "cat"})
print(data)
data["city"]    # doesn't throw error bcs __missing__ has been overriden.
data["city"]  = "Tokyo"
print(data)

print("city" in data)   #we altered the builtin __contains__ function to return False.
