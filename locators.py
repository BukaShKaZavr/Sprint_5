from selenium.webdriver.common.by import By

class AuthorisationLocators:

    login_and_registration = By.XPATH, ".//button[text()='Вход и регистрация']"
    registration_email = By.XPATH, ".//input[@name='email']"
    registration_password = By.XPATH, ".//input[@name='password']"
    registration_confirm = By.XPATH, ".//input[@name='submitPassword']"
    registration_create_account = By.XPATH, ".//button[text()='Создать аккаунт']"
    registration_none_account = By.XPATH, ".//button[text()='Нет аккаунта']"
    registration_fields = By.XPATH, ".//div[@class='input_inputError__fLUP9']"
    registration_error = By.XPATH, ".//span[text()='Ошибка']"
    login_email = By.XPATH, ".//input[@name='email']"
    login_password = By.XPATH, ".//input[@name='password']"
    login_button = By.XPATH, ".//button[text()='Войти']"
    logout_button = By.XPATH, ".//button[text()='Выйти']"

class AdLocators:

    create_ad = By.XPATH, ".//button[text()='Разместить объявление']"
    authorisation_warning = By.XPATH, ".//h1[text()='Чтобы разместить объявление, авторизуйтесь']"
    create_page_title = By.XPATH, ".//h1[text()='Новое объявление']"
    created_card_name = By.XPATH, ".//div[@class='about']/h2"
    search_field = By.XPATH, ".//input[@placeholder='Я хочу купить...']"


class AdCreateLocators:

    name = By.XPATH, ".//input[@name='name']"
    description = By.XPATH, ".//textarea[@name='description']"
    price = By.XPATH, ".//input[@name='price']"
    categories = By.XPATH, ".//div[@class='createListing_inputRow__fmwXw' or @class='createListing_inputRowMobile__pAaTs']//button[@class='dropDownMenu_arrowDown__pfGL1 dropDownMenu_noDefault__wSKsP']"
    categories_dropdown = By.XPATH, ".//div[@class='createListing_inputRow__fmwXw' or @class='createListing_inputRowMobile__pAaTs']//button[@class='dropDownMenu_btn__o8ARs dropDownMenu_noDefault__wSKsP']"
    cities = By.XPATH, ".//div[@class='dropDownMenu_dropMenu__sBxhz' and contains(@style, 'max-width: 760px')]//button[@class= 'dropDownMenu_arrowDown__pfGL1 dropDownMenu_noDefault__wSKsP']"
    cities_dropdown = By.XPATH, ".//div[@class='dropDownMenu_dropMenu__sBxhz' and contains(@style, 'max-width: 760px')]//button[@class = 'dropDownMenu_btn__o8ARs dropDownMenu_noDefault__wSKsP']"
    goods_condition = By.XPATH, ".//div[contains(@class, 'radioUnput_input')]"
    publish = By.XPATH, ".//button[text() = 'Опубликовать']"


class UserLocators:
    profile_icon = By.XPATH, ".//button[@class='circleSmall']"
    username_field = By.XPATH, ".//h3[contains(text(), 'User')]"
    first_card = By.XPATH, ".//div[@class='card']"