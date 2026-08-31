import uuid
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import AuthLocators, HeaderLocators


class TestLogin:
    def test_success_login(self, driver):
        email = f"user_{uuid.uuid4().hex[:8]}@mail.com"
        password = "Qwerty123!"

        driver.find_element(*AuthLocators.LOGIN_REGISTER_BUTTON).click()
        driver.find_element(*AuthLocators.NO_ACCOUNT_BUTTON).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*AuthLocators.CONFIRM_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*AuthLocators.CREATE_ACCOUNT_BUTTON).click()

        wait = WebDriverWait(driver, 10)
        wait.until(EC.visibility_of_element_located(HeaderLocators.LOGOUT_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(AuthLocators.LOGIN_REGISTER_BUTTON)).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*AuthLocators.LOGIN_BUTTON).click()

        user_name = wait.until(EC.visibility_of_element_located(HeaderLocators.USER_NAME))
        avatar = wait.until(EC.visibility_of_element_located(HeaderLocators.USER_AVATAR))
        post_ad_button = wait.until(EC.visibility_of_element_located(HeaderLocators.POST_AD_BUTTON))

        assert user_name.text == "User."
        assert avatar.is_displayed()
        assert post_ad_button.is_displayed()