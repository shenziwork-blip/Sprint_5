import shutil
import uuid
import pytest
from urls import BASE_URL
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import AuthLocators, HeaderLocators


@pytest.fixture
def driver():
    options = Options()
    chrome_binary = (
        shutil.which("google-chrome")
        or shutil.which("google-chrome-stable")
        or shutil.which("chromium")
        or "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    )
    if chrome_binary:
        options.binary_location = chrome_binary

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    driver.get(BASE_URL)
    yield driver
    driver.quit()


@pytest.fixture
def logged_in_driver(driver):
    email = f"user_{uuid.uuid4().hex[:8]}@mail.com"
    password = "Qwerty123!"
    wait = WebDriverWait(driver, 10)

    wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_REGISTER_BUTTON)).click()
    wait.until(EC.element_to_be_clickable(AuthLocators.NO_ACCOUNT_BUTTON)).click()
    wait.until(EC.visibility_of_element_located(AuthLocators.EMAIL_INPUT)).send_keys(email)
    wait.until(EC.visibility_of_element_located(AuthLocators.PASSWORD_INPUT)).send_keys(password)
    wait.until(EC.visibility_of_element_located(AuthLocators.CONFIRM_PASSWORD_INPUT)).send_keys(password)
    wait.until(EC.element_to_be_clickable(AuthLocators.CREATE_ACCOUNT_BUTTON)).click()
    wait.until(EC.visibility_of_element_located(HeaderLocators.USER_NAME))

    yield driver
    