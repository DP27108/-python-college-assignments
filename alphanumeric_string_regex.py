# Assignment 05: Alphanumeric validation using regular expressions

import re

text = input("Enter a string: ")

if re.fullmatch(r"[A-Za-z0-9]+", text):
    print("The string contains only English letters and digits.")
else:
    print("The string contains other characters (or is empty).")
