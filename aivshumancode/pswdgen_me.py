
# https://docs.python.org/3/library/random.html
# this module helped me to generate random characters for the password. It made it faster and easier to randomly choose characters rather than choosing manually.

import random
import string

def generate_password():
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits),
        random.choice(symbols),
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits),
        random.choice(symbols),
    ]
    random.shuffle(password)
    return ''.join(password)

while True:
	print(generate_password())
	answer = input("Generate another one? (yes/no): ")
	if answer != "yes":
		break
