import uuid
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import AuthLocators, HeaderLocators, CreateAdLocators, MyAdsLocators


class TestCreateAd:
    def test_create_ad_unauthorized(self, driver):
        driver.find_element(*HeaderLocators.POST_AD_BUTTON).click()

        wait = WebDriverWait(driver, 10)
        title = wait.until(EC.visibility_of_element_located(AuthLocators.AUTH_REQUIRED_TITLE))

        assert title.text == "Чтобы разместить объявление, авторизуйтесь"

    def test_create_ad_authorized(self, driver):
        email = f"user_{uuid.uuid4().hex[:8]}@mail.com"
        password = "Qwerty123!"
        wait = WebDriverWait(driver, 10)

        wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_REGISTER_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(AuthLocators.NO_ACCOUNT_BUTTON)).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*AuthLocators.CONFIRM_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*AuthLocators.CREATE_ACCOUNT_BUTTON).click()

        wait.until(EC.visibility_of_element_located(HeaderLocators.USER_NAME))
        wait.until(EC.element_to_be_clickable(HeaderLocators.POST_AD_BUTTON))
        driver.find_element(*HeaderLocators.POST_AD_BUTTON).click()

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

        ad_card = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located(MyAdsLocators.AD_BY_TITLE)
        )
        assert ad_card.is_displayed()