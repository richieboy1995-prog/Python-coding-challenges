# FizzBuzz Challenge
# Loop through numbers from 1 to 100.
# Use if, elif and else statements to check whether
# each number is divisible by 3, 5, or both.
# Print "FizzBuzz", "Fizz", "Buzz", or the number
# depending on the result.

# FOR each number from 1 to 100
for number in range(1, 101):

    # IF number is divisible by 3 and 5
    # Print "FizzBuzz"
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")

    # ELSE IF number is divisible by 3
    # Print "FIZZ"
    elif number % 3 == 0:
        print("Fizz")

    # ELSE IF number is divisible by 5
    # Print "BUZZ"
    elif number % 5 == 0:
        print("Buzz")

    # ELSE
    # Print the number
    else:
        print(number)
