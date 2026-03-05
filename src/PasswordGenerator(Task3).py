import secrets
import string

class PasswordGenerator:

	#Constructor
	def __init__(self):
		self.min_length=4
		self.length=0
		self.use_upper=False
		self.use_lower=False
		self.use_numbers=False
		self.use_special=False

	# Get user preferences
	def get_preference(self):

		#Reset values
		self.min_length=4
		self.length=0
		self.use_upper=False
		self.use_lower=False
		self.use_numbers=False
		self.use_special=False

		#Get length
		while True:

			value=input(f"\n Enter Password length (minimum length {self.min_length}): ")

			if value.isdigit() and int(value) >= self.min_length:
				self.length = int(value)
				break

			else:
				print(" Invalid length")

		# Yes/No Category Selection
		def ask(question):

			while True:
				answer = input(question).lower()

				if answer == "y":
					return True
				elif answer == "n":
					return False
				else:
					print(" Enter 'y' or 'n' only.")

		self.use_upper = ask("\n Include uppercase ? (y/n): ")
		self.use_lower = ask(" Include lowercase ? (y/n): ")
		self.use_numbers = ask(" Include numbers ? (y/n): ")
		self.use_special = ask(" Include special characters ? (y/n): ")

		if not (self.use_upper or self.use_lower or self.use_numbers or self.use_special):
			print("\n Select at least one category.\n")
			return self.get_preference()

	# Generate Password
	def generate(self):

		characters = ""
		password = []

		if self.use_upper:
			characters += string.ascii_uppercase
			password.append(secrets.choice(string.ascii_uppercase))

		if self.use_lower:
			characters += string.ascii_lowercase
			password.append(secrets.choice(string.ascii_lowercase))

		if self.use_numbers:
			characters += string.digits
			password.append(secrets.choice(string.digits))

		if self.use_special:
			characters += string.punctuation
			password.append(secrets.choice(string.punctuation))

		while len(password) < self.length:
			password.append(secrets.choice(characters))

		secrets.SystemRandom().shuffle(password)
		return "".join(password)

	# Main Function
	def run(self):

		print("\n Welcome to Password Generator")
		print("\n Tip:Strong passwords use a mix of uppercase,\n lowercase, numbers, and symbols")
		
		while True:
			self.get_preference()
			
			while True:
				result = self.generate()
				print("\n Generated Password: ",result)

				choose = input(
					"\n Press [1]: Generate again (same settings)"
					"\n Press [2]: Change settings"
					"\n Press [3]: Exit\n : "
					)

				if choose == "1":
					continue

				elif choose == "2":
					break

				elif choose == "3":
					print("\n Exiting Program...")
					return

				else:
					print(" Invalid input, Please enter only 1,2 or 3.")
					

if __name__ == "__main__":
	app= PasswordGenerator()
	app.run()