from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from locators import MainPageLocators, LoginModalLocators, RegistrationModalLocators
from data import ExistingUser, RandomData


class TestRegistration:
    def test_registration_success(self, driver):
        email = RandomData.generate_email()
        password = RandomData.generate_password()
        driver.get("https://qa-desk.education-services.ru/")
        driver.find_element(*MainPageLocators.login_button).click()
        WebDriverWait(driver, 3).until(
            expected_conditions.visibility_of_element_located(
                LoginModalLocators.no_account_button
            )
        )
        driver.find_element(*LoginModalLocators.no_account_button).click()
        driver.find_element(*RegistrationModalLocators.email_field).send_keys(email)
        driver.find_element(*RegistrationModalLocators.password_field).send_keys(
            password
        )
        driver.find_element(*RegistrationModalLocators.repeat_password_field).send_keys(
            password
        )
        driver.find_element(*RegistrationModalLocators.registration_button).click()
        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(
                MainPageLocators.user_name
            )
        )

        assert driver.current_url == "https://qa-desk.education-services.ru/"
        assert driver.find_element(*MainPageLocators.user_avatar).is_displayed()
        assert driver.find_element(*MainPageLocators.user_name).text == "User."

    def test_registration_invalid_email(self, driver):
        driver.get("https://qa-desk.education-services.ru/")
        driver.find_element(*MainPageLocators.login_button).click()
        WebDriverWait(driver, 3).until(
            expected_conditions.visibility_of_element_located(
                LoginModalLocators.no_account_button
            )
        )
        driver.find_element(*LoginModalLocators.no_account_button).click()
        WebDriverWait(driver, 3).until(
            expected_conditions.visibility_of_element_located(
                RegistrationModalLocators.email_field
            )
        )
        driver.find_element(*RegistrationModalLocators.email_field).send_keys(
            RandomData.generate_invalid_email()
        )
        driver.find_element(*RegistrationModalLocators.registration_button).click()
        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(
                RegistrationModalLocators.email_error_message
            )
        )

        assert (
            driver.find_element(*RegistrationModalLocators.email_error_message).text
            == "Ошибка"
        )
        assert driver.find_element(
            *RegistrationModalLocators.email_error
        ).is_displayed()
        assert driver.find_element(
            *RegistrationModalLocators.password_error
        ).is_displayed()
        assert driver.find_element(
            *RegistrationModalLocators.repeat_password_error
        ).is_displayed()

    def test_registration_existing_user(self, driver):
        driver.get("https://qa-desk.education-services.ru/")
        driver.find_element(*MainPageLocators.login_button).click()
        WebDriverWait(driver, 3).until(
            expected_conditions.visibility_of_element_located(
                LoginModalLocators.no_account_button
            )
        )
        driver.find_element(*LoginModalLocators.no_account_button).click()

        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(
                RegistrationModalLocators.email_field
            )
        )

        driver.find_element(*RegistrationModalLocators.email_field).send_keys(
            ExistingUser.email
        )

        driver.find_element(*RegistrationModalLocators.password_field).send_keys(
            ExistingUser.password
        )
        driver.find_element(*RegistrationModalLocators.repeat_password_field).send_keys(
            ExistingUser.password
        )
        driver.find_element(*RegistrationModalLocators.registration_button).click()
        WebDriverWait(driver, 10).until(
            expected_conditions.presence_of_element_located(
                RegistrationModalLocators.email_error_message
            )
        )

        assert (
            driver.find_element(*RegistrationModalLocators.email_error_message).text
            == "Ошибка"
        )
        assert driver.find_element(
            *RegistrationModalLocators.email_error
        ).is_displayed()
        assert driver.find_element(
            *RegistrationModalLocators.password_error
        ).is_displayed()
        assert driver.find_element(
            *RegistrationModalLocators.repeat_password_error
        ).is_displayed()
