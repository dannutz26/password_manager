class User:
    def __init__(self, username, password):
        self.__username = username
        self.__password = password

    def get_username(self):
        return self.__username

    def get_password(self):
        return self.__password

    def __eq__(self, other):
        return self.__username == other.__username and self.__password == other.__password