from pageObjects.SwagLabs_Login_Page import Login_Page
import pytest

@pytest.mark.usefixtures("setup")
class Test_SwagLab:

    @pytest.mark.general
    def test_Login_TC01(self,setup):

        self.driver = setup
        lp = Login_Page(self.driver)
        lp.Enter_Username("performance_glitch_user")
        lp.Enter_Password("secret_sauce")
        lp.Click_Login()
        if lp.Validate_LoginStatus() == "Pass":
            assert True
        else:
            assert False

