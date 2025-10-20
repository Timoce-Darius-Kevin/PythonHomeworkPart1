from Homework_Controller.fizzbuzz_controller import fizz_buzz_controller
from Homework_Controller.chunk_size_controller import chunk_size_controller
from Homework_Controller.character_frequency_controller import character_frequency_controller
from Homework_Controller.longest_streak_of_doubles_controller import longest_streak_of_doubles_controller
from Homework_Controller.order_letters_controller import order_letters_controller

def main() -> None:
    print("Select an exercise to run:")
    print("1. FizzBuzz")
    print("2. Split into chunks")
    print("3. Character frequency")
    print("4. Longest streak of doubles in dice rolls (special)")
    print("5. Find word from precedence rules (special)")

    choice = input("Your choice (1/2/3/4/5): >")

    if choice == "1":
        fizz_buzz_controller()
    elif choice == "2":
        chunk_size_controller()
    elif choice == "3":
        character_frequency_controller()
    elif choice == "4":
        longest_streak_of_doubles_controller()
    elif choice == "5":
        order_letters_controller()
    else:
        print("Invalid choice. Please select a digit from 1 to 5.")

if __name__ == "__main__":
    main()