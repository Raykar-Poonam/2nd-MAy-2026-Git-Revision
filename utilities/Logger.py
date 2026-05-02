import logging
import inspect



class loggen:

    @staticmethod
    def generate_Log():
        log_name = inspect.stack()[1][3]
        logger = logging.getLogger(log_name)

        if not logger.handlers:
            logger.setLevel(logging.INFO)

            log_file = logging.FileHandler(
                "C:\\Users\\aksha\\PycharmProjects\\PythonProject3\\Logs\\test_Login_TC01_Logs.log")
            log_format = logging.Formatter(
                "%(asctime)s : %(levelname)s : %(name)s : %(funcName)s : %(lineno)s : %(message)s")
            log_file.setFormatter(log_format)
            logger.addHandler(log_file)

        return logger
