from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from locators import (
    MainPageLocators,
    LoginModalLocators,
    RegistrationModalLocators,
    LogoutButtonLocators,
)
from data import ExistingUser, RandomData


class TestLogout:
    def test_logout_success(self, driver):
        driver.get("https://qa-desk.education-services.ru/")

        driver.find_element(*MainPageLocators.login_button).click()

        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(
                LoginModalLocators.email_field
            )
        )

        driver.find_element(*LoginModalLocators.email_field).send_keys(
            ExistingUser.email
        )

        driver.find_element(*LoginModalLocators.password_field).send_keys(
            ExistingUser.password
        )

        driver.find_element(*LoginModalLocators.login_button).click()

        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(
                MainPageLocators.user_name
            )
        )

        driver.find_element(*LogoutButtonLocators.exit_button).click()

        WebDriverWait(driver, 10).until(
            expected_conditions.invisibility_of_element_located(
                MainPageLocators.user_name
            )
        )

        WebDriverWait(driver, 10).until(
            expected_conditions.invisibility_of_element_located(
                MainPageLocators.user_avatar
            )
        )

        assert driver.find_element(*MainPageLocators.login_button).is_displayed()
