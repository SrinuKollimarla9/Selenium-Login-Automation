"""
Configuration Module
Contains all configuration settings for the test framework
"""

import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager


class Config:
    """
    Configuration class for test settings
    """
    
    # Application URL - Using a public test login page
    BASE_URL = "https://practicetestautomation.com/practice-test-login/"
    
    # Valid credentials for the practice site
    VALID_USERNAME = "student"
    VALID_PASSWORD = "Password123"
    
    # Invalid credentials for testing
    INVALID_USERNAME = "invalidUser"
    INVALID_PASSWORD = "wrongPassword"
    
    # Browser settings
    BROWSER = os.getenv("BROWSER", "chrome")  # chrome or firefox
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
    
    # Timeout settings
    IMPLICIT_WAIT = 10
    EXPLICIT_WAIT = 10
    PAGE_LOAD_TIMEOUT = 30
    
    # Screenshot settings
    SCREENSHOT_ON_FAILURE = True
    
    # Report settings
    REPORT_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "reports")
    
    # Test data for data-driven testing
    TEST_DATA = [
        {"username": "student", "password": "Password123", "expected": "success"},
        {"username": "invalidUser", "password": "Password123", "expected": "failure"},
        {"username": "student", "password": "wrongPassword", "expected": "failure"},
        {"username": "", "password": "Password123", "expected": "failure"},
        {"username": "student", "password": "", "expected": "failure"},
    ]


class BrowserFactory:
    """
    Factory class to create browser instances
    """
    
    @staticmethod
    def get_driver(browser_name="chrome", headless=False):
        """
        Create and return a WebDriver instance
        
        Args:
            browser_name: Name of the browser (chrome/firefox)
            headless: Run browser in headless mode
            
        Returns:
            WebDriver instance
        """
        if browser_name.lower() == "chrome":
            return BrowserFactory._get_chrome_driver(headless)
        elif browser_name.lower() == "firefox":
            return BrowserFactory._get_firefox_driver(headless)
        else:
            raise ValueError(f"Unsupported browser: {browser_name}")
    
    @staticmethod
    def _get_chrome_driver(headless=False):
        """
        Create Chrome WebDriver instance
        
        Args:
            headless: Run Chrome in headless mode
            
        Returns:
            Chrome WebDriver instance
        """
        chrome_options = Options()
        
        if headless:
            chrome_options.add_argument("--headless")
            chrome_options.add_argument("--disable-gpu")
        
        # Additional Chrome options for stability
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])
        
        # Use webdriver-manager to automatically manage ChromeDriver
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        # Set timeouts
        driver.implicitly_wait(Config.IMPLICIT_WAIT)
        driver.set_page_load_timeout(Config.PAGE_LOAD_TIMEOUT)
        
        return driver
    
    @staticmethod
    def _get_firefox_driver(headless=False):
        """
        Create Firefox WebDriver instance
        
        Args:
            headless: Run Firefox in headless mode
            
        Returns:
            Firefox WebDriver instance
        """
        firefox_options = FirefoxOptions()
        
        if headless:
            firefox_options.add_argument("--headless")
        
        # Use webdriver-manager to automatically manage GeckoDriver
        service = Service(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=firefox_options)
        
        # Set timeouts
        driver.implicitly_wait(Config.IMPLICIT_WAIT)
        driver.set_page_load_timeout(Config.PAGE_LOAD_TIMEOUT)
        
        return driver
    
    @staticmethod
    def quit_driver(driver):
        """
        Safely quit the WebDriver instance
        
        Args:
            driver: WebDriver instance to quit
        """
        if driver:
            try:
                driver.quit()
            except Exception as e:
                print(f"Error while quitting driver: {e}")
