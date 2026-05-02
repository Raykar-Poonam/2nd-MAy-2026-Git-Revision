from pageObjects.SwagLabs_Login_Page import Login_Page
import pytest
import allure
from allure_commons.types import AttachmentType
from utilities.Logger import loggen
from utilities import ExcelMethods


@pytest.mark.usefixtures("setup")
class Test_SwagLab:
    log = loggen.generate_Log()
    Excel_path = "C:\\Users\\aksha\\PycharmProjects\\PythonProject3\\testcases\\Test_Data\\Book1.xlsx"

    @pytest.mark.excel
    def test_Login_TC01(self, setup):
        self.log.info("Test Case test_Login_TC01 Started")
        self.log.info("Opening Browser & navigating to SwagLab Login Page")

        self.driver = setup
        lp = Login_Page(self.driver)

        row = ExcelMethods.rownum(self.Excel_path, "Sheet1")

        TestCase_Status_List = []

        for r in range(2, row + 1):
            self.driver.delete_all_cookies()
            self.driver.get("https://www.saucedemo.com/")
            lp = Login_Page(self.driver)

            username = ExcelMethods.readData(self.Excel_path, "Sheet1", r, 2)
            password = ExcelMethods.readData(self.Excel_path, "Sheet1", r, 3)

            self.log.info("Entering Username for row = " + str(r))
            lp.Enter_Username(username)
            self.log.info("Entering Password for row = " + str(r))
            lp.Enter_Password(password)
            self.log.info("CLicking Login Button for row = " + str(r))
            lp.Click_Login()
            self.log.info("Validating Login Status for row = " + str(r))

            Expected_Result = ExcelMethods.readData(self.Excel_path, "Sheet1", r, 4)
            Actual_Result = lp.Validate_LoginStatus()

            if Expected_Result == "Pass" and Actual_Result == "Pass":
                self.log.info("Updating TestCase_Status_List as PASS for row = " + str(r))
                TestCase_Status_List.append("PASS")
                self.log.info("Updating Actual Result Column value in Excel FIle as " + str(Actual_Result) + " for row = " + str(r))
                ExcelMethods.writeData(self.Excel_path, "Sheet1", r, 5, Actual_Result)
                self.log.info("Taking Pass Screenshot for row = " + str(r))
                self.driver.save_screenshot(
                    f"C:\\Users\\aksha\\PycharmProjects\\PythonProject3\\Screenshots\\test_Login_TC01_PASS_for_row_{r}.png")
                self.log.info("Taking Allure Pass Screenshot for row = " + str(r))
                allure.attach(self.driver.get_screenshot_as_png(), name="test_Login_TC01_Pass",
                              attachment_type=AttachmentType.PNG)

            elif Expected_Result == "Fail" and Actual_Result == "Fail":
                self.log.info("Updating TestCase_Status_List as PASS for row = " + str(r))
                TestCase_Status_List.append("PASS")
                self.log.info("Updating Actual Result Column value in Excel FIle as " + str(Actual_Result) + " for row = " + str(r))
                ExcelMethods.writeData(self.Excel_path, "Sheet1", r, 5, Actual_Result)
                self.log.info("Taking Pass Screenshot for row = " + str(r))
                self.driver.save_screenshot(
                    f"C:\\Users\\aksha\\PycharmProjects\\PythonProject3\\Screenshots\\test_Login_TC01_PASS_for_row_{r}.png")
                self.log.info("Taking Allure Pass Screenshot for row = " + str(r))
                allure.attach(self.driver.get_screenshot_as_png(), name="test_Login_TC01_Pass",
                              attachment_type=AttachmentType.PNG)


            else:
                self.log.info("Updating TestCase_Status_List as FAIL for row = " + str(r))
                TestCase_Status_List.append("FAIL")
                self.log.info("Updating Actual Result Column value in Excel FIle as " + str(Actual_Result) + " for row = " + str(r))
                ExcelMethods.writeData(self.Excel_path, "Sheet1", r, 5, Actual_Result)
                self.log.info("Taking Pass Screenshot for row = " + str(r))
                self.driver.save_screenshot(
                    f"C:\\Users\\aksha\\PycharmProjects\\PythonProject3\\Screenshots\\test_Login_TC01_FAIL_for_row_{r}.png")
                self.log.info("Taking Allure Fail Screenshot for row = " + str(r))
                allure.attach(self.driver.get_screenshot_as_png(), name="test_Login_TC01_Fail",
                              attachment_type=AttachmentType.PNG)

        assert "FAIL" not in TestCase_Status_List, " Two or more Testcases Failed"
        self.log.info("TestCase_Status_List" + str(TestCase_Status_List))
        self.log.info("Test Case test_Login_TC01 Completed")
