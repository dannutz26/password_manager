from Service.service import Service
from UI.console import Console
from Domain.custom_except import CustomExcept
import argparse
import sys
import getpass
from Security.security import Security

class App:
    def __init__(self):
        self.__service = Service()
        self.__login = Security(self.__service)
        self.__console = Console(self.__login)

    def run(self):
        self.__check_args()

    def __check_args(self):
        if len(sys.argv) > 2:
            print("Usage: python app.py arg")
            return

        parser = argparse.ArgumentParser()
        parser.add_argument("-a", "--admin", action="store_true", help="Run app in admin mode")
        parser.add_argument("--check", action="store_true", help="Check password strength")
        parser.add_argument("--signup", action="store_true", help="Create a new account")

        args = parser.parse_args()
        self.__run_args(args)

    def __run_args(self, args):
        if args.admin:
            self.__console.run_admin()
            return

        if args.check:
            self.__check_password()
            return

        if args.signup:
            self.__signup()
            return

        self.__console.login()

    def __check_password(self):
        password = getpass.getpass("Password: ")
        try:
            ok = self.__service.check_password(password)
            if ok:
                rating = self.__service.calculate_password_strength(password)
                print(rating)
        except CustomExcept as c:
            print(c.what())

    def __signup(self):
        username = input("Username: ")
        password = getpass.getpass("Password: ")
        confirm_password = getpass.getpass("Confirm Password: ")
        try:
            self.__service.add_user(username, password, confirm_password)
            print("User created successfully!")

            query = input("Do you want to log in? [y/n]")
            if query.lower() == "y":
                self.__console.login()
        except CustomExcept as c:
            print(c.what())