'''
Exercise 1:
FizzBuzz exercise
If a number is divisible by 3, print "Fizz" instead of the number.
If a number is divisible by 5, print "Buzz".
If a number is divisible by both 3 and 5, print "FizzBuzz".
Otherwise, print the number itself.
Implement 2 functions:
- run it for a given number
- run it for the first 100 numbers
'''

def fizz_buzz(n: int) -> str:
    '''
    Returns "Fizz" if n is divisible by 3,
    "Buzz" if n is divisible by 5,
    "FizzBuzz" if n is divisible by both 3 and 5,
    or the number itself as a string if none of the above.
    params:
        n (int): The number to evaluate.
    returns:
        str: "Fizz", "Buzz", "FizzBuzz", or the number as a string
    '''
    result = ''
    if n % 3 == 0:
        result += "Fizz"
    if n % 5 == 0:
        result += "Buzz"
    if result == '':
        result = str(n)
    return result


def run_fizz_buzz_up_to_n(n: int) -> None:
    '''
    Runs the fizz_buzz function for numbers 1 to n and prints the results.
    params:
        n (int): The upper limit (inclusive).
    returns: None
    '''
    for i in range(1, n+1):
        print(fizz_buzz(i))