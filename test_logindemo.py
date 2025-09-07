import pytest
from selenium.webdriver import Chrome,ActionChains
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

@pytest.fixture(scope="function")
def browser_setup():
    opt=Options()
    opt.add_experimental_option("detach",True)
    driver = Chrome(options=opt)

    driver.maximize_window()
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    driver.implicitly_wait(5)
    yield driver   # return
    driver.quit()

def test_login(browser_setup):

    driver = browser_setup

    driver.find_element(By.NAME,"username").send_keys("Admin")
    driver.find_element(By.NAME,"password").send_keys("admin123")

    driver.find_element(By.TAG_NAME,"button").click()

    assert driver.current_url=="https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
    print(driver.current_url)

    print(driver.title)
