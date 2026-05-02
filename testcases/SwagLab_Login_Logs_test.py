from pageObjects.SwagLabs_Login_Page import Login_Page
import pytest
from utilities.readconfigFile import readconfig
from utilities.Logger import loggen


@pytest.mark.usefixtures("setup")
class Test_SwagLab:
    log = loggen.generate_Log()

    @pytest.mark.log
    def test_Login_TC01(self, setup):
        self.log.info("Test Case test_Login_TC01 Started")
        self.log.info("Opening Browser & navigating to SwagLab Login Page")

        self.driver = setup
        lp = Login_Page(self.driver)

        username = readconfig.getUsername()
        password = readconfig.getPassword()

        self.log.info("Entering Username")
        lp.Enter_Username(username)
        self.log.info("Entering Password")
        lp.Enter_Password(password)
        self.log.info("CLicking Login Button")
        lp.Click_Login()
        self.log.info("Validating Login Status")

        if lp.Validate_LoginStatus() == "Pass":
            self.log.info("Login Status Validated")
            self.log.info("Test Case test_Login_TC01 Passed")
            self.log.info("Taking Pass Screenshot")
            self.driver.save_screenshot("C:\\Users\\aksha\\PycharmProjects\\PythonProject3\\Screenshots\\test_Login_TC01_PASS.png")

            assert True
        else:
            self.log.info("Login Status Not Validated")
            self.log.info("Test Case test_Login_TC01 Failed")
            self.log.info("Taking Fail Screenshot")
            self.driver.save_screenshot("C:\\Users\\aksha\\PycharmProjects\\PythonProject3\\Screenshots\\test_Login_TC01_FAIL.png")
            assert False

        self.log.info("Test Case test_Login_TC01 Completed")
