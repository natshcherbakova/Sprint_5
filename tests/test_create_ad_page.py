from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from locators import (
    MainPageLocators,
    LoginModalLocators,
    CreateAdPageLocators,
    ProfilePageLocators,
)
from data import ExistingUser, RandomData


class TestCreateAd:
    def test_create_ad_unauthorized_user(self, driver):
        driver.get("https://qa-desk.education-services.ru/")
        driver.find_element(*MainPageLocators.create_ad_button).click()
        WebDriverWait(driver, 3).until(
            expected_conditions.visibility_of_element_located(
                LoginModalLocators.authorization_title
            )
        )

        assert (
            driver.find_element(*LoginModalLocators.authorization_title).text
            == "Чтобы разместить объявление, авторизуйтесь"
        )

    def test_create_ad_authorized_user(self, driver):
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

        driver.find_element(*MainPageLocators.create_ad_button).click()

        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(
                CreateAdPageLocators.name_field
            )
        )

        driver.find_element(*CreateAdPageLocators.name_field).send_keys(
            RandomData.listing_title
        )
        driver.find_element(*CreateAdPageLocators.description_field).send_keys(
            RandomData.listing_description
        )
        driver.find_element(*CreateAdPageLocators.price_field).send_keys(
            str(RandomData.listing_price)
        )

        driver.find_element(*CreateAdPageLocators.category_dropdown_button).click()

        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(
                CreateAdPageLocators.category_option(RandomData.category)
            )
        )

        driver.find_element(
            *CreateAdPageLocators.category_option(RandomData.category)
        ).click()

        driver.find_element(*CreateAdPageLocators.city_dropdown_button).click()

        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(
                CreateAdPageLocators.city_option(RandomData.city)
            )
        )

        driver.find_element(*CreateAdPageLocators.city_option(RandomData.city)).click()

        driver.find_element(*CreateAdPageLocators.condition_new).click()
        driver.find_element(*CreateAdPageLocators.publish_button).click()

        driver.get("https://qa-desk.education-services.ru/profile")

        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(
                ProfilePageLocators.my_listings_title
            )
        )

        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(
                ProfilePageLocators.listing_title
            )
        )

        listings = driver.find_elements(*ProfilePageLocators.listing_title)

        assert any(RandomData.listing_title in listing.text for listing in listings)
