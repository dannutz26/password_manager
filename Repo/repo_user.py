import json
import os


class RepoUser:
    def __init__(self, crypto):
        self.__crypto = crypto
        self.__file = "../users.json"
        self.__check_file(self.__file)

    @staticmethod
    def __check_file(file) -> None:
        if not os.path.isfile(file):
            with open(file, "w") as json_file:
                json.dump([], json_file, indent=4)

    def __get_data(self):
        with open(self.__file, "r") as json_file:
            return json.load(json_file)

    def __write_data(self, data):
        with open(self.__file, "w") as json_file:
            return json.dump(data, json_file, indent=4)

    # ============= crypto =================================

    def encrypt_data(self, *args):
        encrypted = [self.__crypto.encrypt(arg) for arg in args]
        return encrypted if len(encrypted) > 1 else encrypted[0]

    def decrypt_data(self, *args):
        decrypted = [self.__crypto.decrypt(arg) for arg in args]
        return decrypted if len(decrypted) > 1 else decrypted[0]

    # ================ users =============================

    def add_user(self, user):
        users_list = self.__get_data()
        users_list.append({
            "username": user.get_username(),
            "password": user.get_password()
        })
        self.__write_data(users_list)

    def delete_user(self, user):
        users_list = self.__get_data()
        users_list = [
            u for u in users_list
            if not (self.decrypt_data(u["username"]) == user.get_username()
                    and self.decrypt_data(u["password"]) == user.get_password()
            )
        ]
        self.__write_data(users_list)

    def search_user(self, user):
        users_list = self.__get_data()
        for u in users_list:
            if (self.decrypt_data(u["username"]) == user.get_username()
                    and self.decrypt_data(u["password"]) == user.get_password()):
                return u
        return None

    def get_all(self):
        return self.__get_data()