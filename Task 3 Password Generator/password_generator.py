import random
import string

# Password Generator

# User input for password length
length = int(input("Enter password length: "))

# Character options
characters = (
    string.ascii_letters +
    string.digits +
    string.punctuation
)

# Generate password
password = ""

for i in range(length):
    password += random.choice(characters)

# Display password
print("Generated Password:", password)
