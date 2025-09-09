from Domain.account import Account
from Security.crypto import Crypto
from Domain.custom_except import CustomExcept
from Repo.repo_accounts import RepoAccounts
from Repo.repo_user import RepoUser
from Service.validator import Validator
from Domain.user import User

class Service:
    def __init__(self):
        self.__crypto = Crypto()
        self.__repo_accounts = RepoAccounts(self.__crypto)
        self.__repo_users = RepoUser(self.__crypto)
        self.__validator = Validator()

    # ============= accounts ===============================

    def add_account(self, platform, username, password, logged_user):
        platform, username, password, logged_user = self.__repo_accounts.encrypt_data(platform, username, password, logged_user)
        self.__repo_accounts.add_account(Account(platform, username, password, logged_user))

    def delete_account(self, platform, username, logged_user):
        try :
            if not self.search_account(platform, username, logged_user) is None:
                self.__repo_accounts.delete_account(platform, username, logged_user)
        except CustomExcept:
            raise CustomExcept("User not found!")

    def search_account(self, platform, username, logged_user):
        account = self.__repo_accounts.search_account(platform, username, logged_user)

        if not account is None:
            platform, username, password, user = self.__repo_accounts.decrypt_data(account["platform"], account["username"], account["password"], account["user"])

            if self.__validator.validate_authorization(logged_user, user):
                return Account(platform, username, password, user)
            return None
        return None

    def get_all_accounts(self, logged_user):
        if self.__validator.validate_authorization(logged_user):
            decrypted = []
            encrypted = self.__repo_accounts.get_all()
            for account in encrypted:
                platform, username, password, user = self.__repo_accounts.decrypt_data(account["platform"],
                                                                                       account["username"],
                                                                                       account["password"],
                                                                                       account["user"])
                decrypted.append(Account(platform, username, password, user))

            return decrypted

    # ================ users =============================
    def add_user(self, username, password, confirm_password):
        try:
            ok_user = self.__validator.validate_user(username, password)
            ok_password = self.__validator.check_password(password)
            if password == confirm_password and not self.search_user(username, password) and ok_user and ok_password:
                username, password = self.__repo_users.encrypt_data(username, password)
                self.__repo_users.add_user(User(username, password))
        except CustomExcept as c:
            raise c

    def delete_user(self, username, password):
        try :
            ok_user = self.__validator.validate_user(username, password)
            if self.__repo_users.search_user(username) and ok_user:
                self.__repo_users.delete_user(User(username, password))
            else:
                raise CustomExcept("User not found!")
        except CustomExcept as c:
            raise c

    def search_user(self, username, password):
        try :
            ok_user = self.__validator.validate_user(username, password)
            found_user = self.__repo_users.search_user(User(username, password))
        except CustomExcept as c:
            raise c

        if found_user is None:
            return False
        return True

    def get_all_users(self, logged_user):
        if self.__validator.validate_authorization(logged_user):
            decrypted = []
            encrypted = self.__repo_users.get_all()
            for user in encrypted:
                username, password = self.__repo_accounts.decrypt_data(user["username"], user["password"],)
                decrypted.append(User(username, password))

            return decrypted

    def check_password(self, password):
        try:
            ok = self.__validator.check_password(password)
            return ok
        except CustomExcept as c:
            raise c

    def calculate_password_strength(self, password):
        strength = self.__validator.calculate_password_strenght(password)

        if strength < 40:
            return "weak"

        if strength < 56:
            return "moderate"

        if strength < 72:
            return "strong"

        return "very strong"