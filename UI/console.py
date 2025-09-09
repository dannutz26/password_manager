import getpass
from Domain.custom_except import CustomExcept


class Console:
    def __init__(self, log):
        self.__log = log
        self.__querys = {
            "help": self.__menu,
            "new account": self.__add_account,
            "delete account": self.__delete_account,
            "search account": self.__search_account,
            "check password": self.__check_password
        }

    def run(self):
        print("Running in console mode...")
        while True:
            query = input(">>> ")
            query = query.lower()
            query = query.strip()

            if query == "":
                continue

            if query == "exit":
                break

            if query in self.__querys:
                self.__querys[query]()
            else:
                print("Invalid query!")

    def login(self):
        username = input("Username: ")
        password = getpass.getpass("Password: ")
        if self.__log.login(username, password):
            self.run()
        else:
            print("Invalid username or password!")

    def run_admin(self):
        self.__log.login("admin", "admin")
        self.run()

    def __menu(self):
        print("\nAvailable commands:")
        for command in self.__querys.keys():
            print(f" - {command}")
        print(" - exit\n")

    def __read_account(self):
        user_platform = input("Platform: ")
        user_username = input("Username: ")
        user_password = getpass.getpass("Password: ")
        print()
        return user_platform, user_username, user_password

    def __read_username(self):
        user_platform = input("Platform: ")
        user_username = input("Username: ")
        print()
        return user_platform, user_username

    def __print_account(self, account):
        if account == None:
            print("Account not found!\n")
            return

        print("Platform: ", account.get_platform())
        print("Username: ", account.get_username())
        print("Password: ", account.get_password())
        print()

    def __add_account(self):
        platform, username, password = self.__read_account()
        self.__log.add_account(platform, username, password)

    def __delete_account(self):
        platform, username = self.__read_username()
        self.__log.delete_account(platform, username)

    def __search_account(self):
        platform, username = self.__read_username()
        account = self.__log.search_account(platform, username)
        self.__print_account(account)

    def __check_password(self):
        password = getpass.getpass("Password: ")
        try :
            ok = self.__log.check_password(password)
            if ok:
                rating = self.__log.calculate_password_strength(password)
                print(rating)
        except CustomExcept as c:
            print(c.what())