"""
Algorithm description:
- Read an integer from the user.
- Validate that it is between 2 and 100.
- Try dividing the number by each possible divisor starting at 2.
- If the divisor divides evenly, store it and divide the number down.
- Continue until no more factors are found.
- If nothing was divided out, the original number is prime.
- Print the factors or PRIME.
"""

# Read the number from the user
number = int(input("Input number: "))

# Check the range requirement
if number < 2 or number > 100:
    print("Error: number must be between 2 and 100.")
else:
    factors = []
    divisor = 2

    while divisor * divisor <= number:
        while number % divisor == 0:
            factors.append(divisor)
            number //= divisor

        divisor += 1

    if number > 1:
        factors.append(number)

    if not factors:
        print("PRIME")
    else:
        print(" ".join(map(str, factors)))
