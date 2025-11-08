from abc import ABC, abstractmethod
from collections import UserDict
import uuid
from typing import TypeAlias

T_NICKNAME: TypeAlias = str
T_WEIGHT: TypeAlias = int   


class Owner:
    def __init__(self, name, age, address):
        self.name = name    
        self.age = age    
        self.address = address

    def is_this_owner_exist(self, name: str, age: int, address: str):
        return self.name == name and self.age == age and self.address == address

    def info(self):
        vocab = {"name": self.name, "age": self.age, 'address': self.address}   
        return vocab      

class Animal(ABC):
    def __init__(self, nickname: T_NICKNAME, weight: T_WEIGHT = 5):
        self.nickname = nickname
        self.weight = weight

    @abstractmethod
    def say(self):
        pass

    def change_weight(self, weight: T_WEIGHT):
        self.weight = weight

    def add_owner(self, owner: Owner):
        self.owner = owner     
                    

class Dog(Animal):
    def __init__(self, nickname: T_NICKNAME, weight: T_WEIGHT, breed, owner):
        self.breed = breed
        self.owner = owner
        super().__init__(nickname, weight)

    def say(self):
        return "Woof"

    def who_is_owner(self):
        return self.owner.info()

class Cat(Animal):
    def say(self):
        return "Meow"
    
class AnimalBook(UserDict):
    def __str__(self):
        return '/n'.join([f'{id}: {animal.nickname}, {animal.weight}' for id, animal in self.data.items()])

    def add_animal(self, animal: Animal):
        is_added = self.is_animal_in_the_book(animal.nickname)
        if is_added:
            raise ValueError("Animal with this name already exists.")
        
        animal_id = uuid.uuid4()
        self.data[animal_id] = animal

    def is_animal_in_the_book(self, nickname: T_NICKNAME):
        animals = self.data.values()
        target_animal = list(filter(lambda animal: animal.nickname == nickname, animals))
        return bool(target_animal)
    
    def get_animal_id(self, nickname):
        for id, animal in self.data.items():
            if animal.nickname == nickname:
                return id
            
        raise ValueError('No animal with this name in the book.')    

    def find_owner_in_book(self, name, age, address):
        for animal_record in self.data.values():
            if hasattr(animal_record, "owner"):
                if animal_record.owner.is_this_owner_exist(name, age, address):
                    return animal_record.owner
        
        return None
    
    def add_owner_to_animal(self, pet_id: str, owner: Owner):
        self.data[pet_id].add_owner(owner)