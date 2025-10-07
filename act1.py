# 1. Basic Function
def calculate_area(length, width):
    """Returns the area of a rectangle."""
    return length * width
print("Area: ", calculate_area(5, 7))
# 2. Default Parameter
def greet_user(name, greeting="Hello"):
    """Returns a greeting message. """
    return f"{greeting}, {name}!"
print(greet_user("Alice"))
print(greet_user("Ahron", "Good morning")) 
# 3. *args Practice
def find_max(*args):
    """Returns the largest number from the given arguments (without using max())."""
    if not args:
        return None  
    largest = args[0]
    for num in args:
        if num > largest:
            largest = num
    return largest
print("Max value:", find_max(10, 25, 3, 9, 27))
# 4. **kwargs Practice
def create_user_profile(first_name, last_name, **kwargs):
    """Returns a dictionary with user profile details."""
    profile = {'first_name': first_name, 'last_name': last_name}
    profile.update(kwargs)
    return profile
print(create_user_profile("Jane", "Doe", age=28, city="Paris", role="Engineer"))