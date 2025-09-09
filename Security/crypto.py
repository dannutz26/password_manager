from cryptography.fernet import Fernet
import os

class Crypto:
    def __init__(self):
        self.__key_file = "../key.key"
        self.__generate_key()
        self.__fernet = Fernet(self.__get_key())

    def __generate_key(self):
        if not os.path.isfile(self.__key_file):
            key = Fernet.generate_key()
            with open(self.__key_file, "wb") as key_file:
                key_file.write(key)

    def __get_key(self):
        with open(self.__key_file, "rb") as key_file:
            return key_file.read()

    def encrypt(self, text) -> str:
        return self.__fernet.encrypt(text.encode()).decode()

    def decrypt(self, text) -> str:
        return self.__fernet.decrypt(text).decode()