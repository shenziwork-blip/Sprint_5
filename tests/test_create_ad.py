from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import AuthLocators, HeaderLocators, CreateAdLocators, MyAdsLocators


class TestCreateAd:
    def test_create_ad_unauthorized(self, driver):
        wait = WebDriverWait(driver, 10)
        wait.until(EC.element_to_be_clickable(HeaderLocators.POST_AD_BUTTON)).click()

        assert wait.until(
            EC.visibility_of_element_located(AuthLocators.AUTH_REQUIRED_TITLE)
        ).is_displayed()

    def test_create_ad_authorized(self, logged_in_driver):
        driver = logged_in_driver
        wait = WebDriverWait(driver, 10)


        wait.until(EC.visibility_of_element_located(HeaderLocators.USER_NAME))
        wait.until(EC.element_to_be_clickable(HeaderLocators.POST_AD_BUTTON)).click()

        title_input = wait.until(EC.element_to_be_clickable(CreateAdLocators.TITLE_INPUT))
        title_input.send_keys("Рено логан")

        description = wait.until(EC.presence_of_element_located(CreateAdLocators.DESCRIPTION_INPUT))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", description)
        description.send_keys("Тестовое объявление")

        price = wait.until(EC.presence_of_element_located(CreateAdLocators.PRICE_INPUT))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", price)
        price.send_keys("150000")

        category = wait.until(EC.element_to_be_clickable(CreateAdLocators.CATEGORY_DROPDOWN))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", category)
        category.click()
        books = wait.until(EC.presence_of_element_located(CreateAdLocators.DROPDOWN_OPTION_BOOKS))
        driver.execute_script("arguments[0].click();", books)

        city = wait.until(EC.element_to_be_clickable(CreateAdLocators.CITY_DROPDOWN))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", city)
        city.click()
        kazan = wait.until(EC.presence_of_element_located(CreateAdLocators.DROPDOWN_OPTION_KAZAN))
        driver.execute_script("arguments[0].click();", kazan)

        condition = wait.until(EC.element_to_be_clickable(CreateAdLocators.CONDITION_USED))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", condition)
        condition.click()

        publish = wait.until(EC.element_to_be_clickable(CreateAdLocators.PUBLISH_BUTTON))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", publish)
        publish.click()

        WebDriverWait(driver, 15).until(
            EC.invisibility_of_element_located(CreateAdLocators.PUBLISH_BUTTON)
        )
        avatar = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(HeaderLocators.USER_AVATAR)
        )
        avatar.click()

        assert WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located(MyAdsLocators.AD_BY_TITLE)
        ).is_displayed()
        