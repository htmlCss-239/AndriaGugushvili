
class Animal:
    def __init__(self, name, age, species):
        self._name=name
        self._age=age
        self._species=species

    def getName(self):
        return self._name
    def getAge(self):
        return self._age
    def getSpecies(self):
        return self._species
    def setName(self, x:str):
        self._name=x
    def setAge(self, y:int):
        self._age=y
    def setSpecies(self, z:str):
        self._age=z
    
    def MakeSound(self):
        raise NotImplementedError("this shouold be overridden in a subclass")
    def __str__(self, name, age, species):
        return f'{self}\'s name is {name}, he\'s {age} years old, he\'s of the {species} species'
class Lion(Animal):
    def __init__(self, name, age, species):
        super().__init__(name, age, species)
    def __init__(self,mane_lenght):
        self.mane_lenght=mane_lenght
    def MakeSound(self):
        return super().MakeSound("The Lion does not concern himself with front-end")
    def getName(self):
        return super().getName()
    def getAge(self):
        return super().getAge()
    def getSpecies(self):
        return super().getSpecies()
class Bird(Animal):
    def __init__(self, name, age, species):
        super().__init__(name, age, species)
    def __init__(self,wingspan):
        self.wingspan=wingspan
    def MakeSound(self):
        return super().MakeSound("the bird chirps")
    def getName(self):
        return super().getName()
    def getAge(self):
        return super().getAge()
    def getSpecies(self):
        return super().getSpecies()
class Bird(Animal):
    def __init__(self, name, age, species):
        super().__init__(name, age, species)
    def __init__(self,trunk_length):
        self.trunk_length=trunk_length
    def MakeSound(self):
        return super().MakeSound("the elephant toots")
    def getName(self):
        return super().getName()
    def getAge(self):
        return super().getAge()
    def getSpecies(self):
        return super().getSpecies()
class Zookeeper:
    def __init__(self, animals):
        self.animals=[]
    def add_animal(self, animal):
        self.animals.append(animal)
        if not isinstance(animal, Animal):
            raise TypeError('ts hasnt yet been added')
        
    
        