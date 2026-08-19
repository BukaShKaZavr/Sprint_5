from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import AuthorisationLocators, UserLocators
import data


class TestLogout:
    def test_logout_success(self, browser_full_registration):
        browser_full_registration.find_element(*AuthorisationLocators.logout_button).click()
        WebDriverWait(browser_full_registration, 5).until(
            expected_conditions.visibility_of_element_located(AuthorisationLocators.login_and_registration)).click()
        WebDriverWait(browser_full_registration, 5).until(
            expected_conditions.visibility_of_element_located(AuthorisationLocators.login_button))
        browser_full_registration.find_element(*AuthorisationLocators.login_email).send_keys(data.valid_user)
        browser_full_registration.find_element(*AuthorisationLocators.login_password).send_keys(data.password)
        browser_full_registration.find_element(*AuthorisationLocators.login_button).click()
        WebDriverWait(browser_full_registration, 5).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.logout_button)).click()
        WebDriverWait(browser_full_registration, 5).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.login_and_registration))
        assert (browser_full_registration.find_element(*AuthorisationLocators.login_and_registration).is_displayed()
                and len(browser_full_registration.find_elements(*UserLocators.username_field)) == 0
                and len(browser_full_registration.find_elements(*UserLocators.profile_icon)) == 0)