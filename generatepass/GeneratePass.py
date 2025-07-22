import random
import string


class GeneratePass:
    def generate(self, length=8):
        if length < 8:
            raise ValueError("Password length must be at least 8 characters.")
        
        # Define character sets
        lowercase = string.ascii_lowercase
        uppercase = string.ascii_uppercase
        digits = string.digits
        special_characters = "#@!$%^&*()-_=+[]{};:,.<>?/~`"
        
        # Ensure the password contains at least one of each character type
        password = [
            random.choice(lowercase),
            random.choice(uppercase),
            random.choice(digits),
            random.choice(special_characters)
        ]

        # Fill the rest of the password length with random choices from all character sets
        all_characters = lowercase + uppercase + digits + special_characters
        password += random.choices(all_characters, k=length - 4)

        # Shuffle the resulting password list to ensure randomness
        random.shuffle(password)

        # Join the list into a string and return
        return ''.join(password)