import math
# def function to calculate LCM using recursion
def lcm(x, y):
    if x == y: # Base case: if x and y are equal, return their value
        return x
    elif x < y: # Recursive case: calculate LCM using the formula
        return lcm(x + 1, y) if y % (x + 1) == 0 else lcm(x + 1, y)
    else:
        return lcm(x, y + 1) if x % (y + 1) == 0 else lcm(x, y + 1)

# def function to calculate GCD
def gcd(x, y):
    if y == 0:
        return x
    else:
        return gcd(y, x % y)

# Main function to take input and compute LCM
def main():
    # Get user input for both x and y
    x = int(input("Enter a value for x: "))
    y = int(input("Enter a value for y: "))

    # Check if values are positive
    if x <= 0 or y <= 0:
        print("Please enter positive values only.")
        return

    # Calculate LCM using the formula: LCM(x, y) = (x * y) / GCD(x, y)
    lcm_value = (x * y) // gcd(x, y)

    # Display the result
    print(f"\nThe LCM of {x} and {y} is {lcm_value}")


# Run the program
if __name__ == "__main__":
    main()
