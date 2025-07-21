import random
import string


class GeneratePass:
    def __init__(self, length=8):
        self.length = length

    def generate(self):
        # Define the character pool
        uppercase = string.ascii_uppercase  # A-Z
        lowercase = string.ascii_lowercase  # a-z
        digits = string.digits              # 0-9
        special_characters = string.punctuation  # Special characters

        # Ensure the password contains at least one character from each category
        password = [
            random.choice(uppercase),
            random.choice(lowercase),
            random.choice(digits),
            random.choice(special_characters)
        ]

        # Fill the remaining length with random choices from all categories
        all_characters = uppercase + lowercase + digits + special_characters
        password += random.choices(all_characters, k=self.length - 4)

        # Shuffle the password list to ensure randomness
        random.shuffle(password)

        # Convert list to string
        return ''.join(password)