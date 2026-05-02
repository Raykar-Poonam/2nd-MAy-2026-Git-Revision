from pageObjects.SwagLabs_Login_Page import Login_Page
import pytest
from utilities.readconfigFile import readconfig


@pytest.mark.usefixtures("setup")
class Test_SwagLab:

    @pytest.mark.config
    def test_Login_TC01(self, setup):

        self.driver = setup
        lp = Login_Page(self.driver)

        username = readconfig.getUsername()
        password = readconfig.getPassword()

        lp.Enter_Username(username)
        lp.Enter_Password(password)
        lp.Click_Login()
        if lp.Validate_LoginStatus() == "Pass":
            assert True
        else:
            assert False
