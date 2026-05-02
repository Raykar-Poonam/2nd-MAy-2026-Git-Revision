from selenium import webdriver
import pytest
from selenium.webdriver.chrome.options import Options


@pytest.fixture()
def setup():
    chrome_options = Options()

    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    }

    chrome_options.add_experimental_option("prefs", prefs)

    driver = webdriver.Chrome(options=chrome_options)

    # driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")
    yield driver
    driver.quit()


@pytest.fixture(params=[("performance_glitch_user", "secret_sauce", "Pass"),
                        ("performance_glitch_user1", "secret_sauce", "Fail"),
                        ("performance_glitch_user", "secret_sauce1", "Fail"),
                        ("performance_glitch_user1", "secret_sauce1", "Fail")])
def dataforlogin(request):
    return request.param

