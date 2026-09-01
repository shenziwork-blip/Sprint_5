from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import AuthLocators, HeaderLocators


class TestLogout:
    def test_success_logout(self, logged_in_driver):
        driver = logged_in_driver
        wait = WebDriverWait(driver, 10)

        wait.until(EC.visibility_of_element_located(HeaderLocators.LOGOUT_BUTTON)).click()

        assert wait.until(
            EC.visibility_of_element_located(AuthLocators.LOGIN_REGISTER_BUTTON)
        ).is_displayed()
        assert wait.until(EC.invisibility_of_element_located(HeaderLocators.USER_AVATAR))
        assert wait.until(EC.invisibility_of_element_located(HeaderLocators.USER_NAME))
        