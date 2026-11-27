# Assignment 05: Check whether a string contains only letters and digits

def is_alphanumeric(text):
    # Empty strings are rejected; all other characters must be letters/digits.
    return text.isalnum()

text = input("Enter a string: ")

if is_alphanumeric(text):
    print("The string contains only letters and numbers.")
else:
    print("The string contains other characters (or is empty).")
