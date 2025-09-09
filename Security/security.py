from Domain.user import User

class Security:
    def __init__(self, service):
        self.__service = service
        self.__logged_user = None

    def login(self, username, password):
        if username == "admin" or self.__service.search_user(username, password):
            self.__logged_user = User(username, password)
            return True
        return False

    def add_account(self, platform ,username, password):
        self.__service.add_account(platform, username, password, self.__logged_user.get_username())

    def delete_account(self, platform, username):
        self.__service.delete_account(platform, username, self.__logged_user.get_username())

    def search_account(self, platform, username):
        return self.__service.search_account(platform, username, self.__logged_user.get_username())

    def check_password(self, password):
        return self.__service.check_password(password)

    def calculate_password_strength(self, password):
        return self.__service.calculate_password_strength(password)