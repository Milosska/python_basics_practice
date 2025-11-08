from classes import AnimalBook, Cat, Dog, Owner
from decorators import input_error

def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

@input_error
def add_animal(args, animals_book: AnimalBook):
    animal, nickname, *data = args
    new_animal = None
    if animal.lower() == 'cat':
        new_animal = Cat(nickname, data)
    elif animal.lower() == 'dog':
        new_animal = Dog(nickname, data)    
    else:
        raise ValueError("Invalid animal type")
    
    animals_book.add_animal(new_animal)
    return "Animal added."

@input_error
def add_owner(args, animals_book: AnimalBook):
    nickname, name, age, address = args
    animal_id = animals_book.get_animal_id(nickname)
    owner = animals_book.find_owner_in_book(name, int(age), address)
    if not owner:
        owner = Owner(name, int(age), address)
    
    animals_book.add_owner_to_animal(animal_id, owner)
    return f"Owner for {nickname} added."