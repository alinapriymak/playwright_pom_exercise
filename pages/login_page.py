from playwright.sync_api import Page


class LoginPage:
    URL = 'https://zimaev.github.io/pom/'
    INVALID_CREDENTIALS_MESSAGE = 'Invalid credentials. Please try again.'

    def __init__(self, page: Page) -> None:
        self.page = page


        self.username_input = page.locator('#username')
        self.password_input = page.locator('#password')
        self.login_button = page.locator('#login')
        self.error_message = page.locator('#errorAlert')


    def navigate(self) -> None:
        """Открывает страницу логина."""
        self.page.goto(self.URL)

    
    def login(self, username: str, password: str) -> None:
        """Выполняет вход с заданными учетными данными."""
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()


    def get_error_message(self) -> None:
        """Возвращает текст сообщения об ошибке."""
        return self.error_message.inner_text()
    
