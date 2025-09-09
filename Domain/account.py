class Account:
    def __init__(self, platform, username, password, user):
        self.__platform = platform
        self.__username = username
        self.__password = password
        self.__user = user

    def get_platform(self):
        return self.__platform

    def get_username(self):
        return self.__username

    def get_password(self):
        return self.__password

    def get_user(self):
        return self.__user

    def __eq__(self, other):
        if self.get_platform() != other.get_platform():
            return False

        if self.get_username() != other.get_username():
            return False

        if self.get_password() != other.get_password():
            return False

        if self.get_user() != other.get_user():
            return False
        
        return True