from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import UserLocators, AdLocators, AdCreateLocators
import data
import random

class TestAdCreating:

    def test_ad_creating_failed(self, driver):
        WebDriverWait(driver, 3).until(
            expected_conditions.visibility_of_element_located(AdLocators.create_ad)).click()
        WebDriverWait(driver, 3).until(
            expected_conditions.visibility_of_element_located(AdLocators.authorisation_warning))
        assert driver.find_element(*AdLocators.authorisation_warning).is_displayed()

    def test_ad_creating_success(self, browser_full_registration):
        browser_full_registration.find_element(*AdLocators.create_ad).click()
        WebDriverWait(browser_full_registration, 5).until(
            expected_conditions.visibility_of_element_located(AdLocators.create_page_title))
        browser_full_registration.find_element(*AdCreateLocators.name).send_keys(data.random_ad_name)
        browser_full_registration.find_element(*AdCreateLocators.description).send_keys(data.random_ad_description)
        browser_full_registration.find_element(*AdCreateLocators.price).send_keys(data.random_ad_price)
        browser_full_registration.find_element(*AdCreateLocators.categories).click()
        random.choice(browser_full_registration.find_elements(*AdCreateLocators.categories_dropdown)).click()
        browser_full_registration.find_element(*AdCreateLocators.cities).click()
        random.choice(browser_full_registration.find_elements(*AdCreateLocators.cities_dropdown)).click()
        random.choice(browser_full_registration.find_elements(*AdCreateLocators.goods_condition)).click()
        browser_full_registration.find_element(*AdCreateLocators.publish).click()
        WebDriverWait(browser_full_registration, 5).until(
            expected_conditions.visibility_of_element_located((By.XPATH, ".//input[@placeholder='Я хочу купить...']")))
        browser_full_registration.find_element(*UserLocators.profile_icon).click()
        WebDriverWait(browser_full_registration, 5).until(
            expected_conditions.visibility_of_element_located(UserLocators.first_card))
        assert browser_full_registration.find_element(*UserLocators.first_card).is_displayed() and browser_full_registration.find_element(*AdLocators.created_card_name).text == data.random_ad_name
