import json
import os

class RepoAccounts:
    def __init__(self, crypto):
        self.__crypto = crypto
        self.__file = "../accounts.json"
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
            json.dump(data, json_file, indent=4)

    # ============= crypto =================================

    def encrypt_data(self, *args):
        encrypted = [self.__crypto.encrypt(arg) for arg in args]
        return encrypted if len(encrypted) > 1 else encrypted[0]

    def decrypt_data(self, *args):
        decrypted = [self.__crypto.decrypt(arg) for arg in args]
        return decrypted if len(decrypted) > 1 else decrypted[0]

    # ============= accounts ===============================

    def add_account(self, account):
        accounts = self.__get_data()
        accounts.append({
            "platform": account.get_platform(),
            "username": account.get_username(),
            "password": account.get_password(),
            "user": account.get_user()
        })
        self.__write_data(accounts)

    def delete_account(self, platform, username, user):
        accounts = self.__get_data()
        accounts = [
            account for account in accounts
            if not (self.decrypt_data(account["platform"]) == platform
                    and self.decrypt_data(account["username"]) == username
                    and self.decrypt_data(account["user"]) == user
            )
        ]
        self.__write_data(accounts)

    def search_account(self, platform, username, user):
        accounts = self.__get_data()
        for account in accounts:
            if (self.decrypt_data(account["platform"]) == platform
                    and self.decrypt_data(account["username"]) == username
                    and self.decrypt_data(account["user"]) == user):
                return account
        return None

    def get_all(self):
        return self.__get_data()