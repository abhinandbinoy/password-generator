
import random
import string

# Character categories
uppercase = string.ascii_uppercase
lowercase = string.ascii_lowercase
numbers = string.digits
symbols = string.punctuation

# Combine all character categories
characters = uppercase + lowercase + numbers + symbols

password = ""

try:
    # Get password length from the user
    length = int(input("Enter password length: "))

    # Validate password length
    if length <= 5:
        print("Password length must be greater than 5.")

    elif length >= 65:
        print("Please enter a password length below 65.")

    else:
        # Generate at least one character from each category
        password += random.choice(uppercase)
        password += random.choice(lowercase)
        password += random.choice(numbers)
        password += random.choice(symbols)

        # Generate the remaining characters
        for i in range(length - 4):
            a = random.choice(characters)
            password += a

        # Display the generated password
        print("Generated password:", password)

except ValueError:
    print("Invalid input! Please enter a valid number.")
