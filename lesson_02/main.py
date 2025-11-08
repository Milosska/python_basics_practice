from handlers import parse_input, add_animal, add_owner
from classes import AnimalBook

def main():
    book = AnimalBook()
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_animal(args, book))

        elif command == "add-owner":
            print(add_owner(args, book))       
        
        else:
            print("Invalid command.", end=None)

if __name__ == "__main__":
    main()