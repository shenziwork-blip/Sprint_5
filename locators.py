from selenium.webdriver.common.by import By


class AuthLocators:
    LOGIN_REGISTER_BUTTON = (By.XPATH, '//button[text()="Вход и регистрация"]')
    NO_ACCOUNT_BUTTON = (By.XPATH, '//button[text()="Нет аккаунта"]')
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    CONFIRM_PASSWORD_INPUT = (By.NAME, "submitPassword")
    CREATE_ACCOUNT_BUTTON = (By.XPATH, '//button[text()="Создать аккаунт"]')
    EMAIL_FIELD_ERROR = (By.CSS_SELECTOR, 'div[class*="inputError"] input[name="email"]')
    PASSWORD_FIELD_ERROR = (By.CSS_SELECTOR, 'div[class*="inputError"] input[name="password"]')
    CONFIRM_PASSWORD_FIELD_ERROR = (By.CSS_SELECTOR, 'div[class*="inputError"] input[name="submitPassword"]')
    EMAIL_ERROR_TEXT = (By.XPATH, '//span[text()="Ошибка"]')
    LOGIN_BUTTON = (By.XPATH, '//button[text()="Войти"]')
    AUTH_REQUIRED_TITLE = (By.XPATH, '//h1[text()="Чтобы разместить объявление, авторизуйтесь"]')


class HeaderLocators:
    POST_AD_BUTTON = (By.XPATH, '//button[text()="Разместить объявление"]')
    USER_AVATAR = (By.CSS_SELECTOR, "svg.svgSmall")
    USER_NAME = (By.CSS_SELECTOR, "h3.profileText.name")
    LOGOUT_BUTTON = (By.XPATH, '//button[text()="Выйти"]')


class CreateAdLocators:
    TITLE_INPUT = (By.NAME, "name")
    DESCRIPTION_INPUT = (By.CSS_SELECTOR, 'textarea[name="description"]')
    PRICE_INPUT = (By.NAME, "price")
    CONDITION_NEW = (By.XPATH, '//label[text()="Новый"]')
    CONDITION_USED = (By.XPATH, '//label[text()="Б/У"]')
    CATEGORY_DROPDOWN = (By.NAME, "category")
    CITY_DROPDOWN = (By.NAME, "city")
    DROPDOWN_OPTION_BOOKS = (By.XPATH, '//span[contains(text(), "Книги")]')
    DROPDOWN_OPTION_KAZAN = (By.XPATH, '//span[contains(text(), "Казань")]')
    PUBLISH_BUTTON = (By.XPATH, '//button[text()="Опубликовать"]')


class MyAdsLocators:
    AD_BY_TITLE = (By.XPATH, '//h2[contains(text(), "Рено логан")]')
    