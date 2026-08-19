import pytest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import urls
import data
from locators import AuthorisationLocators


@pytest.fixture(scope='function')
def driver():
    driver = webdriver.Chrome()
    driver.get(urls.doska_url)
    yield driver
    driver.quit()

@pytest.fixture(scope='function')
def browser_pre_registration():
    driver = webdriver.Chrome()
    driver.get(urls.doska_url)
    WebDriverWait(driver, 3).until(
        expected_conditions.element_to_be_clickable(AuthorisationLocators.login_and_registration)).click()
    WebDriverWait(driver, 3).until(
        expected_conditions.element_to_be_clickable(AuthorisationLocators.registration_none_account)).click()
    WebDriverWait(driver, 3).until(
        expected_conditions.visibility_of_element_located(AuthorisationLocators.login_and_registration))
    yield driver
    driver.quit()

@pytest.fixture(scope='function')
def browser_full_registration():
    driver = webdriver.Chrome()
    driver.get(urls.doska_url)
    WebDriverWait(driver, 3).until(
        expected_conditions.element_to_be_clickable(AuthorisationLocators.login_and_registration)).click()
    WebDriverWait(driver, 3).until(
        expected_conditions.element_to_be_clickable(AuthorisationLocators.registration_none_account)).click()
    WebDriverWait(driver, 3).until(
        expected_conditions.visibility_of_element_located(AuthorisationLocators.login_and_registration))
    driver.find_element(*AuthorisationLocators.registration_email).send_keys(data.valid_user)
    driver.find_element(*AuthorisationLocators.registration_password).send_keys(data.password)
    driver.find_element(*AuthorisationLocators.registration_confirm).send_keys(data.password)
    driver.find_element(*AuthorisationLocators.registration_create_account).click()
    WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(AuthorisationLocators.logout_button))
    yield driver
    driver.quit()

