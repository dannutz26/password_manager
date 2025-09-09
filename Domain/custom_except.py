class CustomExcept(Exception):
    def __init__(self, text=""):
        self.__errors = []

    def add_error(self, text):
        self.__errors.append(text)

    def what(self):
        if not self.__errors:
            return ""
        return "\n".join(self.__errors)
