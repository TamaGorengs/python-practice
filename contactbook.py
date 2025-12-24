import string

password = input("Please input your password: ")

has_upper = False
has_lower = False
has_digit = False
has_special = False

for char in password:
    if char.isupper():
        has_upper = True
    elif char.islower():
        has_lower = True
    elif char.isdigit():
        has_digit = True
    elif char in string.punctuation:
        has_special = True

if len(password) >= 8 and has_upper and has_lower and has_digit and has_special:
    print("✓ Strong password!")
elif len(password) < 8:
    print("Too Short")
elif has_upper == False:
    print("Need upper case")
elif has_lower == False:
    print("Need lower case")
elif has_digit == False:
    print("need number")
elif has_special == False:
    print("Need symbols")