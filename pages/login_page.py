"""
Login Page Object Model
This module contains the Page Object Model for the login page.
It follows the POM design pattern to separate test logic from page elements.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import os


class LoginPage:
    """
    Page Object Model for Login Page
    Contains all locators and methods for login functionality
    """
    
    # Locators using different strategies
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "submit")
    ERROR_MESSAGE = (By.ID, "error")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".success")
    LOGOUT_BUTTON = (By.LINK_TEXT, "Logout")
    
    def __init__(self, driver):
        """
        Initialize the LoginPage with WebDriver instance
        
        Args:
            driver: Selenium WebDriver instance
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def navigate_to_login_page(self, url):
        """
        Navigate to the login page
        
        Args:
            url: URL of the login page
        """
        self.driver.get(url)
        self.driver.maximize_window()
    
    def enter_username(self, username):
        """
        Enter username in the username field
        
        Args:
            username: Username to enter
        """
        try:
            username_field = self.wait.until(
                EC.presence_of_element_located(self.USERNAME_INPUT)
            )
            username_field.clear()
            username_field.send_keys(username)
        except TimeoutException:
            raise Exception("Username field not found or not interactable")
    
    def enter_password(self, password):
        """
        Enter password in the password field
        
        Args:
            password: Password to enter
        """
        try:
            password_field = self.wait.until(
                EC.presence_of_element_located(self.PASSWORD_INPUT)
            )
            password_field.clear()
            password_field.send_keys(password)
        except TimeoutException:
            raise Exception("Password field not found or not interactable")
    
    def click_login_button(self):
        """
        Click the login button
        """
        try:
            login_btn = self.wait.until(
                EC.element_to_be_clickable(self.LOGIN_BUTTON)
            )
            login_btn.click()
        except TimeoutException:
            raise Exception("Login button not found or not clickable")
    
    def perform_login(self, username, password):
        """
        Complete login action with username and password
        
        Args:
            username: Username to login
            password: Password to login
        """
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
    
    def get_error_message(self):
        """
        Get the error message displayed on the page
        
        Returns:
            str: Error message text
        """
        try:
            error_element = self.wait.until(
                EC.visibility_of_element_located(self.ERROR_MESSAGE)
            )
            return error_element.text
        except TimeoutException:
            return None
    
    def get_success_message(self):
        """
        Get the success message displayed on the page
        
        Returns:
            str: Success message text
        """
        try:
            success_element = self.wait.until(
                EC.visibility_of_element_located(self.SUCCESS_MESSAGE)
            )
            return success_element.text
        except TimeoutException:
            return None
    
    def is_login_successful(self):
        """
        Check if login was successful by verifying logout button presence
        
        Returns:
            bool: True if login successful, False otherwise
        """
        try:
            self.wait.until(
                EC.presence_of_element_located(self.LOGOUT_BUTTON)
            )
            return True
        except TimeoutException:
            return False
    
    def is_on_login_page(self):
        """
        Verify if currently on login page
        
        Returns:
            bool: True if on login page, False otherwise
        """
        try:
            self.wait.until(
                EC.presence_of_element_located(self.USERNAME_INPUT)
            )
            return True
        except TimeoutException:
            return False
    
    def take_screenshot(self, name):
        """
        Take screenshot and save to reports folder
        
        Args:
            name: Name for the screenshot file
        """
        screenshot_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "reports")
        os.makedirs(screenshot_dir, exist_ok=True)
        screenshot_path = os.path.join(screenshot_dir, f"{name}.png")
        self.driver.save_screenshot(screenshot_path)
        return screenshot_path
