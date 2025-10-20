from ..Homework.fizzbuzz import fizz_buzz, run_fizz_buzz_up_to_n

def fizz_buzz_controller() -> None:
    choice = input("Choose option 1 for Fizzbuzz for a given number\nChoose option 2 for Fizzbuzz for the first 100 numbers:\nYour choice: >")
    if choice == "1":
        given_number = input("Enter a number: >")
        print(fizz_buzz(int(given_number)))
    elif choice == "2":
        run_fizz_buzz_up_to_n(100)