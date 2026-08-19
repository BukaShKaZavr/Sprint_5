from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import AuthorisationLocators, UserLocators
import data
import urls


class TestLogin:

    def test_login_success(self, browser_full_registration):
        browser_full_registration.find_element(*AuthorisationLocators.logout_button).click()
        WebDriverWait(browser_full_registration, 5).until(
            expected_conditions.visibility_of_element_located(AuthorisationLocators.login_and_registration)).click()
        WebDriverWait(browser_full_registration, 3).until(
            expected_conditions.visibility_of_element_located(AuthorisationLocators.login_button))
        browser_full_registration.find_element(*AuthorisationLocators.login_email).send_keys(data.valid_user)
        browser_full_registration.find_element(*AuthorisationLocators.login_password).send_keys(data.password)
        browser_full_registration.find_element(*AuthorisationLocators.login_button).click()
        WebDriverWait(browser_full_registration, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.logout_button))
        assert (browser_full_registration.current_url == urls.login_url
                and browser_full_registration.find_element(*UserLocators.username_field).is_displayed()
                and browser_full_registration.find_element(*UserLocators.profile_icon).is_displayed())
