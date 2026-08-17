from selenium.webdriver.common.by import By


class MainPageLocators:
    # главная страница

    # кнопка входа в аккаунт или регистрации
    login_button = (By.XPATH, "//button[text() = 'Вход и регистрация']")

    # кнопка размещения объявления
    create_ad_button = (By.XPATH, "//button[text() = 'Разместить объявление']")

    # имя пользователя
    user_name = (By.XPATH, "//h3[text() = 'User.']")

    # кнопка с аватаром
    user_avatar = (By.CSS_SELECTOR, "button.circleSmall")


class RegistrationModalLocators:
    # модальное окно с регистрацией

    # поле ввода электронной почты
    email_field = (By.XPATH, "//input[@name = 'email']")

    # поле ввода пароля
    password_field = (By.XPATH, "//input[@name = 'password']")

    # поле ввода повтора пароля
    repeat_password_field = (By.XPATH, "//input[@name = 'submitPassword']")

    # кнопка создания аккаунта
    registration_button = (By.XPATH, "//button[text() = 'Создать аккаунт']")

    # сообщение об ошибке под Email
    email_error_message = (By.XPATH, "//span[text() = 'Ошибка']")

    # поле электронная почта выделена красным
    email_error = (
        By.XPATH,
        "//input[@name = 'email']/ancestor::div[contains(@class, 'inputError')]",
    )

    # поле пароль выделена красным
    password_error = (
        By.XPATH,
        "//input[@name = 'password']/ancestor::div[contains(@class, 'inputError')]",
    )

    # поле повторить пароль выделена красным
    repeat_password_error = (
        By.XPATH,
        "//input[@name = 'submitPassword']/ancestor::div[contains(@class, 'inputError')]",
    )


class LoginModalLocators:
    # модальное окно с авторизацией

    # поле ввода электронной почты
    email_field = (By.XPATH, "//input[@name = 'email']")

    # поле ввода пароля
    password_field = (By.XPATH, "//input[@name = 'password']")

    # кнопка войти
    login_button = (By.XPATH, "//button[text() = 'Войти']")

    # кнопка нет аккаунта
    no_account_button = (By.XPATH, "//button[text() = 'Нет аккаунта']")

    # заголовок модального окна
    authorization_title = (
        By.XPATH,
        "//h1[normalize-space()='Чтобы разместить объявление, авторизуйтесь']",
    )


class LogoutButtonLocators:
    # кнопка с деавторизацией

    # кнопка выхода
    exit_button = (By.XPATH, "//button[text() = 'Выйти']")


class CreateAdPageLocators:
    # страница добавления объявления

    # поле название
    name_field = (By.XPATH, "//input[@name='name']")

    # поле описание товара
    description_field = (By.XPATH, "//textarea[@name='description']")

    # поле стоимость
    price_field = (By.XPATH, "//input[@name='price']")

    # кнопка открытия Dropdown категорий
    category_dropdown_button = (
        By.XPATH,
        "//input[@name='category']/following-sibling::button",
    )

    # вариант категории в открытом Dropdown
    @staticmethod
    def category_option(category):
        return (
            By.XPATH,
            f"//button[.//span[normalize-space()='{category}']]",
        )

    # кнопка открытия Dropdown городов
    city_dropdown_button = (
        By.XPATH,
        "//input[@name='city']/following-sibling::button",
    )

    # вариант города в открытом Dropdown
    @staticmethod
    def city_option(city):
        return (
            By.XPATH,
            f"//button[.//span[normalize-space()='{city}']]",
        )

    # radioButton "Новое"
    condition_new = (
        By.XPATH,
        "//label[normalize-space()='Новый']",
    )

    # radioButton "Б/У"
    condition_used = (
        By.XPATH,
        "//label[normalize-space()='Б/У']",
    )

    # кнопка публикации
    publish_button = (
        By.XPATH,
        "//button[@type='submit' and normalize-space()='Опубликовать']",
    )


class ProfilePageLocators:
    # страница профиля

    # заголовок мои объявления на странице профиля
    my_listings_title = (
        By.XPATH,
        "//h1[normalize-space()='Мои объявления']",
    )

    # карточки объявлений в блоке мои объявления
    listing_card = (
        By.CSS_SELECTOR,
        "div.card",
    )

    # название объявления внутри карточки
    listing_title = (
        By.CSS_SELECTOR,
        "div.card .description",
    )

    # объявление по названию
    @staticmethod
    def listing_by_title(title):
        return (
            By.XPATH,
            f"//div[contains(@class, 'card')]//*[contains(text(), '{title}')]",
        )
