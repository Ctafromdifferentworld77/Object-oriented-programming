class Parrot:
    # class attribute
    species = "bird"
    #instance attribute
    def __init__(self, name, age):
        self. name = name
        self.age = age
# instantiate the Parrot class
blu = Parrot ("Blu", 10)
WOo = Parrot("Woo", 15)
print(blu.species)
print(blu.age)
print(WOo.species)
print(WOo.age)