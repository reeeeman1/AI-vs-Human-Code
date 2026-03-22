import random
import string


def generate_password(length=8):
	lowercase = string.ascii_lowercase
	uppercase = string.ascii_uppercase
	digits = string.digits
	symbols = string.punctuation

	password_chars = [
		random.choice(lowercase),
		random.choice(uppercase),
		random.choice(digits),
		random.choice(symbols),
	]

	all_characters = lowercase + uppercase + digits + symbols

	while len(password_chars) < length:
		password_chars.append(random.choice(all_characters))

	random.shuffle(password_chars)
	return ''.join(password_chars)


while True:
	print(f"Generated password: {generate_password()}")
	answer = input("Generate another one? (yes/no): ").strip().lower()

	if answer != "yes":
		break
