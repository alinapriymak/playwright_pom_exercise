from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage 
from playwright.sync_api import expect
import pytest
import allure


@allure.feature('Авторизация')
@allure.story('Авторизация с существующими учетными данными')
@allure.severity(allure.severity_level.CRITICAL)
@allure.title('Авторизаиция с корректными учетными данными')
@pytest.mark.parametrize('username, password', [
    ('user', 'user'),
    ('admin', 'admin')
])
def test_login_success(login_page, dashboard_page, username, password):
    with allure.step('Открыть страницу авторизации'):
        login_page.navigate()
    with allure.step('Ввести в форму авторизации недействительные учетные данные'):
        login_page.login(username, password)

    with allure.step('Отображается приветственное сообщение с именем пользователя'):
        dashboard_page.assert_welcome_message(f"Welcome {username}")



@allure.feature('Авторизация')
@allure.story('Авторизации с недействительными учетными данными')
@allure.severity(allure.severity_level.CRITICAL)
@allure.title('Авторизаиця с недействительными учетными данными')
def test_login_failure(login_page):
    with allure.step('Открыть страницу авторизации'):
        login_page.navigate()
    with allure.step('Ввести в форму авторизации недействительные учетные данные'):
        login_page.login('invalid_user', 'invalid_password')
    
    with allure.step('Отображается ошибка - Invalid credentials. Please try again.'):
        expect(login_page.page).to_have_url(LoginPage.URL)
        expect(login_page.error_message).to_have_text(LoginPage.INVALID_CREDENTIALS_MESSAGE) 