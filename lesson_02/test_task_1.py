from classes import AnimalBook, Cat

animal_book = AnimalBook()
simon_cat = Cat('Simon', 5)
animal_book.add_animal(simon_cat)
print(animal_book)