import uuid
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import AuthLocators, HeaderLocators


class TestRegistration:
    def test_success_registration(self, driver):
        email = f"user_{uuid.uuid4().hex[:8]}@mail.com"
        password = "Qwerty123!"

        driver.find_element(*AuthLocators.LOGIN_REGISTER_BUTTON).click()
        driver.find_element(*AuthLocators.NO_ACCOUNT_BUTTON).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*AuthLocators.CONFIRM_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*AuthLocators.CREATE_ACCOUNT_BUTTON).click()

        wait = WebDriverWait(driver, 10)
        user_name = wait.until(EC.visibility_of_element_located(HeaderLocators.USER_NAME))
        avatar = wait.until(EC.visibility_of_element_located(HeaderLocators.USER_AVATAR))
        post_ad_button = wait.until(EC.visibility_of_element_located(HeaderLocators.POST_AD_BUTTON))

        assert user_name.text == "User."
        assert avatar.is_displayed()
        assert post_ad_button.is_displayed()

    def test_registration_invalid_email(self, driver):
        driver.find_element(*AuthLocators.LOGIN_REGISTER_BUTTON).click()
        driver.find_element(*AuthLocators.NO_ACCOUNT_BUTTON).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys("shenziwork.com")
        driver.find_element(*AuthLocators.CREATE_ACCOUNT_BUTTON).click()

        wait = WebDriverWait(driver, 10)
        email_error = wait.until(EC.visibility_of_element_located(AuthLocators.EMAIL_FIELD_ERROR))
        password_error = wait.until(EC.visibility_of_element_located(AuthLocators.PASSWORD_FIELD_ERROR))
        confirm_error = wait.until(EC.visibility_of_element_located(AuthLocators.CONFIRM_PASSWORD_FIELD_ERROR))
        error_text = wait.until(EC.visibility_of_element_located(AuthLocators.EMAIL_ERROR_TEXT))

        assert email_error.is_displayed()
        assert password_error.is_displayed()
        assert confirm_error.is_displayed()
        assert error_text.text == "Ошибка"

    def test_registration_existing_user(self, driver):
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
        wait.until(EC.visibility_of_element_located(AuthLocators.NO_ACCOUNT_BUTTON)).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*AuthLocators.CONFIRM_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*AuthLocators.CREATE_ACCOUNT_BUTTON).click()

        email_error = wait.until(EC.visibility_of_element_located(AuthLocators.EMAIL_FIELD_ERROR))
        password_error = wait.until(EC.visibility_of_element_located(AuthLocators.PASSWORD_FIELD_ERROR))
        confirm_error = wait.until(EC.visibility_of_element_located(AuthLocators.CONFIRM_PASSWORD_FIELD_ERROR))
        error_text = wait.until(EC.visibility_of_element_located(AuthLocators.EMAIL_ERROR_TEXT))

        assert email_error.is_displayed()
        assert password_error.is_displayed()
        assert confirm_error.is_displayed()
        assert error_text.text == "Ошибка"