import pytest
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import AuthorisationLocators, UserLocators
import data
import urls


class TestRegistration:

    def test_registration_success(self, browser_pre_registration):
        browser_pre_registration.find_element(*AuthorisationLocators.registration_email).send_keys(data.valid_user)
        browser_pre_registration.find_element(*AuthorisationLocators.registration_password).send_keys(data.password)
        browser_pre_registration.find_element(*AuthorisationLocators.registration_confirm).send_keys(data.password)
        browser_pre_registration.find_element(*AuthorisationLocators.registration_create_account).click()
        WebDriverWait(browser_pre_registration, 3).until(expected_conditions.visibility_of_element_located(UserLocators.profile_icon))
        assert browser_pre_registration.current_url == urls.registration_url
        assert browser_pre_registration.find_element(*UserLocators.username_field).is_displayed()
        assert browser_pre_registration.find_element(*UserLocators.profile_icon).is_displayed()

    @pytest.mark.parametrize("invalid_user", [data.invalid_user, data.existing_user])
    def test_registration_invalid_users_red_border(self, browser_pre_registration, invalid_user):
        browser_pre_registration.find_element(*AuthorisationLocators.registration_email).send_keys(invalid_user)
        browser_pre_registration.find_element(*AuthorisationLocators.registration_password).send_keys(data.password)
        browser_pre_registration.find_element(*AuthorisationLocators.registration_confirm).send_keys(data.password)
        browser_pre_registration.find_element(*AuthorisationLocators.registration_create_account).click()
        WebDriverWait(browser_pre_registration, 3).until(
            expected_conditions.visibility_of_element_located(AuthorisationLocators.registration_error))
        fields = browser_pre_registration.find_elements(*AuthorisationLocators.registration_fields)
        for field in fields:
            assert data.error_border_colour in field.value_of_css_property('border')

    @pytest.mark.parametrize("invalid_user", [data.invalid_user, data.existing_user])
    def test_registration_invalid_users_error_under_email(self, browser_pre_registration, invalid_user):
        browser_pre_registration.find_element(*AuthorisationLocators.registration_email).send_keys(invalid_user)
        browser_pre_registration.find_element(*AuthorisationLocators.registration_password).send_keys(data.password)
        browser_pre_registration.find_element(*AuthorisationLocators.registration_confirm).send_keys(data.password)
        browser_pre_registration.find_element(*AuthorisationLocators.registration_create_account).click()
        WebDriverWait(browser_pre_registration, 3).until(
            expected_conditions.visibility_of_element_located(AuthorisationLocators.registration_error))
        assert browser_pre_registration.find_element(*AuthorisationLocators.registration_error).is_displayed()