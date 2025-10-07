import datetime

# 1. Slicing & Methods
full_name = input("Enter your full name (first and last): ").strip()
names = full_name.split()
first_name = names[0].capitalize()
last_name = names[-1].capitalize()

print(f"First Name: {first_name}")
print(f"Last Name: {last_name}")


# 2. Formatting
date_str = "20241006"  # fixed timestamp
file_name = f"{first_name.lower()}_{last_name.lower()}_report_{date_str}.txt"
print(f"Formatted file name: {file_name}")


# 3. Validation & Search
def is_valid_password(password):
    """Checks if password is at least 8 characters long and contains at least one digit."""
    if len(password) < 8:
        return False
    has_digit = any(char.isdigit() for char in password)
    return has_digit

print(is_valid_password("abc123"))      
print(is_valid_password("password1"))   
print(is_valid_password("qwerty7"))      
print(is_valid_password("asdfghjk9")) 

# 4. Complex Manipullation
def reverse_words(sentence):
    """Reverses the order of words in a sentence."""
    words = sentence.split()
    reversed_sentence = " ".join(reversed(words))
    return reversed_sentence

print(reverse_words("Fronda Vince Danielle"))  