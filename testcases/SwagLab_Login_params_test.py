from pageObjects.SwagLabs_Login_Page import Login_Page
import pytest
import allure
from allure_commons.types import AttachmentType
from utilities.Logger import loggen


@pytest.mark.usefixtures("setup")
class Test_SwagLab:
    log = loggen.generate_Log()

    @pytest.mark.params
    def test_Login_TC01(self, setup, dataforlogin):
        self.log.info("Test Case test_Login_TC01 Started")
        self.log.info("Opening Browser & navigating to SwagLab Login Page")

        self.driver = setup
        lp = Login_Page(self.driver)

        username = dataforlogin[0]
        password = dataforlogin[1]

        self.log.info("Entering Username")
        lp.Enter_Username(username)
        self.log.info("Entering Password")
        lp.Enter_Password(password)
        self.log.info("CLicking Login Button")
        lp.Click_Login()
        self.log.info("Validating Login Status")

        Expected_Result = dataforlogin[2]
        Actual_Result = lp.Validate_LoginStatus()

        TestCase_Status_List = []
        if Expected_Result == "Pass" and Actual_Result == "Pass":
            self.log.info("Updating TestCase_Status_List as PASS ")
            TestCase_Status_List.append("PASS")
            self.log.info("Taking Pass Screenshot")
            self.driver.save_screenshot(
                "C:\\Users\\aksha\\PycharmProjects\\PythonProject3\\Screenshots\\test_Login_TC01_PASS.png")
            self.log.info("Taking Allure Pass Screenshot")
            allure.attach(self.driver.get_screenshot_as_png(), name="test_Login_TC01_Pass",
                          attachment_type=AttachmentType.PNG)

        elif Expected_Result == "Fail" and Actual_Result == "Fail":
            self.log.info("Updating TestCase_Status_List as PASS ")
            TestCase_Status_List.append("PASS")
            self.log.info("Taking Pass Screenshot")
            self.driver.save_screenshot(
                "C:\\Users\\aksha\\PycharmProjects\\PythonProject3\\Screenshots\\test_Login_TC01_PASS.png")
            self.log.info("Taking Allure Pass Screenshot")
            allure.attach(self.driver.get_screenshot_as_png(), name="test_Login_TC01_Pass",
                          attachment_type=AttachmentType.PNG)


        else:
            self.log.info("Updating TestCase_Status_List as FAIL ")
            TestCase_Status_List.append("FAIL")
            self.log.info("Taking Pass Screenshot")
            self.driver.save_screenshot(
                "C:\\Users\\aksha\\PycharmProjects\\PythonProject3\\Screenshots\\test_Login_TC01_PASS.png")
            self.log.info("Taking Allure Fail Screenshot")
            allure.attach(self.driver.get_screenshot_as_png(), name="test_Login_TC01_Fail",
                          attachment_type=AttachmentType.PNG)

        assert "FAIL" not in TestCase_Status_List, "Two or more testcases have Failed"
        self.log.info("TestCase_Status_List" + str(TestCase_Status_List))
        self.log.info("Test Case test_Login_TC01 Completed")


