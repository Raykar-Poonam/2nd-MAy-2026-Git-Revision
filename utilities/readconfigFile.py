import configparser

config = configparser.RawConfigParser()
config.read("C:\\Users\\aksha\\PycharmProjects\\PythonProject3\\Configuration\\config.ini")


class readconfig:

    @staticmethod
    def getUsername():
        Username = config.get("login data", "username")
        return Username

    @staticmethod
    def getPassword():
        Password = config.get("login data", "password")
        return Password
