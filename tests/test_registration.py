import uuid
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import AuthLocators, HeaderLocators


class TestRegistration:
    def test_success_registration(self, driver):
        email = f"user_{uuid.uuid4().hex[:8]}@mail.com"
        password = "Qwerty123!"
        wait = WebDriverWait(driver, 10)

        wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_REGISTER_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(AuthLocators.NO_ACCOUNT_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(AuthLocators.EMAIL_INPUT)).send_keys(email)
        wait.until(EC.visibility_of_element_located(AuthLocators.PASSWORD_INPUT)).send_keys(password)
        wait.until(EC.visibility_of_element_located(AuthLocators.CONFIRM_PASSWORD_INPUT)).send_keys(password)
        wait.until(EC.element_to_be_clickable(AuthLocators.CREATE_ACCOUNT_BUTTON)).click()

        assert wait.until(
            EC.visibility_of_element_located(HeaderLocators.USER_NAME)
        ).is_displayed()
        assert wait.until(
            EC.visibility_of_element_located(HeaderLocators.USER_AVATAR)
        ).is_displayed()
        assert wait.until(
            EC.visibility_of_element_located(HeaderLocators.POST_AD_BUTTON)
        ).is_displayed()

    def test_registration_invalid_email(self, driver):
        wait = WebDriverWait(driver, 10)

        wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_REGISTER_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(AuthLocators.NO_ACCOUNT_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(AuthLocators.EMAIL_INPUT)).send_keys("shenziwork.com")
        wait.until(EC.element_to_be_clickable(AuthLocators.CREATE_ACCOUNT_BUTTON)).click()

        assert wait.until(
            EC.visibility_of_element_located(AuthLocators.EMAIL_FIELD_ERROR)
        ).is_displayed()
        assert wait.until(
            EC.visibility_of_element_located(AuthLocators.PASSWORD_FIELD_ERROR)
        ).is_displayed()
        assert wait.until(
            EC.visibility_of_element_located(AuthLocators.CONFIRM_PASSWORD_FIELD_ERROR)
        ).is_displayed()
        assert wait.until(
            EC.visibility_of_element_located(AuthLocators.EMAIL_ERROR_TEXT)
        ).is_displayed()

    def test_registration_existing_user(self, driver):
        email = f"user_{uuid.uuid4().hex[:8]}@mail.com"
        password = "Qwerty123!"
        wait = WebDriverWait(driver, 10)

        wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_REGISTER_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(AuthLocators.NO_ACCOUNT_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(AuthLocators.EMAIL_INPUT)).send_keys(email)
        wait.until(EC.visibility_of_element_located(AuthLocators.PASSWORD_INPUT)).send_keys(password)
        wait.until(EC.visibility_of_element_located(AuthLocators.CONFIRM_PASSWORD_INPUT)).send_keys(password)
        wait.until(EC.element_to_be_clickable(AuthLocators.CREATE_ACCOUNT_BUTTON)).click()

        wait.until(EC.visibility_of_element_located(HeaderLocators.LOGOUT_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(AuthLocators.LOGIN_REGISTER_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(AuthLocators.NO_ACCOUNT_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(AuthLocators.EMAIL_INPUT)).send_keys(email)
        wait.until(EC.visibility_of_element_located(AuthLocators.PASSWORD_INPUT)).send_keys(password)
        wait.until(EC.visibility_of_element_located(AuthLocators.CONFIRM_PASSWORD_INPUT)).send_keys(password)
        wait.until(EC.element_to_be_clickable(AuthLocators.CREATE_ACCOUNT_BUTTON)).click()

        assert wait.until(
            EC.visibility_of_element_located(AuthLocators.EMAIL_FIELD_ERROR)
        ).is_displayed()
        assert wait.until(
            EC.visibility_of_element_located(AuthLocators.PASSWORD_FIELD_ERROR)
        ).is_displayed()
        assert wait.until(
            EC.visibility_of_element_located(AuthLocators.CONFIRM_PASSWORD_FIELD_ERROR)
        ).is_displayed()
        assert wait.until(
            EC.visibility_of_element_located(AuthLocators.EMAIL_ERROR_TEXT)
        ).is_displayed()
        