# LABORATORY ACTIVITY: WORKING WITH PYTHON FUNCTION ARGUMENTS


import sys

# Setting up a helpful separator function for cleaner output
def print_separator(title):
    print("\n" + "="*50)
    print(f"  {title}")
    print("="*50)


## Part 1 — Basic Function Arguments
print_separator("Part 1: Basic Function Arguments")

def describe_pet(animal_type, pet_name):
    """Prints a description of a pet using positional arguments."""
    print(f"I have a {animal_type} and its name is {pet_name}.")

# Task: Call the function three times
describe_pet("hamster", "Chip")
describe_pet("dog", "Max")
describe_pet("iguana", "Godzilla")


## Part 2 — Positional vs Keyword Arguments
print_separator("Part 2: Positional vs Keyword Arguments")

# Task: Call the function using positional arguments
print("--- Using Positional Arguments (Order Matters) ---")
# Arguments are mapped based on their position: 1st argument -> animal_type, 2nd argument -> pet_name
describe_pet("parrot", "Squawk") 

# Task: Call the function using keyword arguments (reverse the order)
print("\n--- Using Keyword Arguments (Order Doesn't Matter) ---")
# Arguments are mapped based on their name: pet_name="Cleo", animal_type="cat"
describe_pet(pet_name="Cleo", animal_type="cat") 



## Part 3 — Default Arguments
print_separator("Part 3: Default Arguments")

# Modified function with a default argument for animal_type
def describe_pet(pet_name, animal_type="dog"):
    """Prints a description, defaulting the animal_type to 'dog'."""
    print(f"I have a {animal_type} and its name is {pet_name}.")

# Task: Call describe_pet("Brownie") (uses default "dog")
print("--- Using Default Argument ('dog') ---")
describe_pet("Brownie") 

# Task: Call describe_pet("Nugget", "chicken") (overrides default)
print("\n--- Overriding Default Argument ('chicken') ---")
describe_pet("Nugget", "chicken")



## Part 4 — Create Your Own Function: order_drink
print_separator("Part 4: Create Your Own Function: order_drink")

def order_drink(drink, size="medium", iced=False):
    """Creates a custom drink order using default arguments."""
    ice_status = "iced" if iced else "hot"
    
    # Capitalize the drink for a cleaner output
    return f"Your order: {size} {ice_status} {drink.lower()}"

# Task 1: Order a default drink (medium hot)
print("1. Default Order:")
print(order_drink("Coffee"))

# Task 2: Order a large hot chocolate (no ice)
print("\n2. Large Hot Chocolate:")
# Note: We must specify iced=False using a keyword argument here
print(order_drink("Chocolate", size="large", iced=False))

# Task 3: Order a small iced milk tea (iced = True)
print("\n3. Small Iced Milk Tea:")
# Note: We can omit the 'iced' argument if we rely on positional order, 
# but using keywords makes it clearer.
print(order_drink("Milk Tea", "small", True))



## Part 5 — Mini Challenge (Calculator)
print_separator("Part 5: Mini Challenge (Calculator)")

def compute(operation, num1, num2=1):
    """
    Performs basic arithmetic operations with a default value for num2.
    num1 and num2 are assumed to be numbers.
    """
    if operation == "add":
        result = num1 + num2
    elif operation == "multiply":
        result = num1 * num2
    elif operation == "subtract":
        result = num1 - num2
    else:
        return "Invalid operation"
    
    return f"Operation: {operation}, Result: {result}"

# Task: compute("add", 5, 10)
print("1. Add (Positional):")
print(compute("add", 5, 10))

# Task: compute("multiply", num1=3, num2=4)
print("\n2. Multiply (Keyword):")
print(compute("multiply", num1=3, num2=4))

# Task: compute("subtract", 20) (use default num2=1)
print("\n3. Subtract (Using Default num2=1):")
print(compute("subtract", 20))

# Task: Try an invalid operation
print("\n4. Invalid Operation:")
print(compute("divide", 2, 10))