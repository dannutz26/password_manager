import math
from Domain.custom_except import CustomExcept
import string

class Validator:
    @staticmethod
    def validate_account(platform, username, password) -> bool:
        c = CustomExcept()

        if platform == "":
            c.add_error("Platform is required!")

        if username == "":
            c.add_error("Username is required!")

        if password == "":
            c.add_error("Password is required!")

        if not c.what() == "":
            raise c
        return True

    @staticmethod
    def validate_user(username, password) -> bool:
        c = CustomExcept()

        if username == "":
            c.add_error("Username is required!")

        if password == "":
            c.add_error("Password is required!")

        if not c.what() == "":
            raise c
        return True

    @staticmethod
    def validate_authorization(logged_user, search_user="") -> bool:
        if logged_user is None:
            return False

        if logged_user == "admin":
            return True

        if logged_user == search_user:
            return True

        return False

    def check_password(self, password):
        c = CustomExcept()
        if len(password) < 8:
            c.add_error("Password is too short!")

        upper_count = self.__uppercase_count(password)
        if upper_count == 0:
            c.add_error("At least one uppercase letter is required!")

        lower_count = self.__lowercase_count(password)
        if lower_count == 0:
            c.add_error("At least one lowercase letter is required!")

        num_count = self.__num_count(password)
        if num_count == 0:
            c.add_error("At least one number is required!")

        special_count = self.__special_count(password)
        if special_count == 0:
            c.add_error("At least one special character is required!")

        if not c.what() == "":
            raise c
        return True

    @staticmethod
    def __uppercase_count(password) -> int:
        return sum(1 for c in password if c.isupper())

    @staticmethod
    def __lowercase_count(password) -> int:
        return sum(1 for c in password if c.islower())

    @staticmethod
    def __num_count(password) -> int:
        return sum(1 for c in password if c.isnumeric())

    @staticmethod
    def __special_count(password) -> int:
        return sum(1 for c in password if c in string.punctuation)

    @staticmethod
    def calculate_password_strenght(password):
        length = len(password)

        charset = 0
        if any(c.islower() for c in password):
            charset += 26
        if any(c.isupper() for c in password):
            charset += 26
        if any(c.isdigit() for c in password):
            charset += 10
        if any(not c.isalnum() for c in password):
            charset += 32

        enthropy = length * math.log2(charset)
        return enthropy