from selenium.webdriver.common.by import By

class Login_Page:
    Input_Username_ID = "user-name"
    Input_Password_ID = "password"
    Button_Login_XPATH = "//*[@id='login-button']"
    Validate_LoginStatus_XPATH = "//div[@class='app_logo']"

    def __init__(self,driver):
        self.driver = driver

    def Enter_Username(self,username):
        self.driver.find_element(By.ID,self.Input_Username_ID).send_keys(username)

    def Enter_Password(self,password):
        self.driver.find_element(By.ID,self.Input_Password_ID).send_keys(password)

    def Click_Login(self):
        self.driver.find_element(By.XPATH,self.Button_Login_XPATH).click()

    def Validate_LoginStatus(self):
        try:
            self.driver.find_element(By.XPATH,self.Validate_LoginStatus_XPATH)
            return "Pass"
        except:
            return "Fail"
