"""
Login Test Suite
Comprehensive test cases for login functionality using PyTest framework
Implements data-driven testing and follows best practices for SDET role
"""

import pytest
import sys
import os
from datetime import datetime

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from pages.login_page import LoginPage
from utils.config import Config, BrowserFactory


class TestLogin:
    """
    Test class for Login functionality
    Contains all test cases related to login feature
    """
    
    @pytest.fixture(scope="function")
    def setup(self):
        """
        Setup fixture - runs before each test
        Creates WebDriver instance and initializes LoginPage
        
        Yields:
            tuple: (driver, login_page) instances
        """
        # Initialize driver
        self.driver = BrowserFactory.get_driver(
            browser_name=Config.BROWSER,
            headless=Config.HEADLESS
        )
        
        # Initialize Page Object
        self.login_page = LoginPage(self.driver)
        
        # Navigate to login page
        self.login_page.navigate_to_login_page(Config.BASE_URL)
        
        yield self.driver, self.login_page
        
        # Teardown - runs after each test
        BrowserFactory.quit_driver(self.driver)
    
    @pytest.fixture(scope="function", autouse=True)
    def capture_screenshot_on_failure(self, request, setup):
        """
        Fixture to capture screenshot on test failure
        
        Args:
            request: PyTest request object
            setup: Setup fixture
        """
        yield
        
        # Check if test failed
        if request.node.rep_call.failed if hasattr(request.node, 'rep_call') else False:
            if Config.SCREENSHOT_ON_FAILURE:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                screenshot_name = f"{request.node.name}_{timestamp}_FAILED"
                self.login_page.take_screenshot(screenshot_name)
                print(f"\n📸 Screenshot captured: {screenshot_name}.png")
    
    @pytest.hookimpl(tryfirst=True, hookwrapper=True)
    def pytest_runtest_makereport(item, call):
        """
        Hook to capture test result for screenshot fixture
        """
        outcome = yield
        rep = outcome.get_result()
        setattr(item, f"rep_{rep.when}", rep)
    
    # ==================== TEST CASES ====================
    
    def test_valid_login(self, setup):
        """
        Test Case: TC_LOGIN_001
        Verify successful login with valid credentials
        
        Steps:
            1. Navigate to login page
            2. Enter valid username
            3. Enter valid password
            4. Click login button
            5. Verify successful login
        
        Expected Result: User should be logged in successfully
        """
        driver, login_page = setup
        
        # Perform login
        login_page.perform_login(Config.VALID_USERNAME, Config.VALID_PASSWORD)
        
        # Verify login success
        assert login_page.is_login_successful(), "Login failed with valid credentials"
        
        # Additional verification
        success_msg = login_page.get_success_message()
        assert success_msg is not None, "Success message not displayed"
        
        print("\n✅ Test Passed: Valid login successful")
    
    def test_invalid_username(self, setup):
        """
        Test Case: TC_LOGIN_002
        Verify login fails with invalid username
        
        Steps:
            1. Navigate to login page
            2. Enter invalid username
            3. Enter valid password
            4. Click login button
            5. Verify error message is displayed
        
        Expected Result: Login should fail with appropriate error message
        """
        driver, login_page = setup
        
        # Perform login with invalid username
        login_page.perform_login(Config.INVALID_USERNAME, Config.VALID_PASSWORD)
        
        # Verify login failure
        assert not login_page.is_login_successful(), "Login succeeded with invalid username"
        
        # Verify error message
        error_msg = login_page.get_error_message()
        assert error_msg is not None, "Error message not displayed"
        assert "username" in error_msg.lower() or "invalid" in error_msg.lower(), \
            f"Unexpected error message: {error_msg}"
        
        print(f"\n✅ Test Passed: Invalid username rejected - Error: {error_msg}")
    
    def test_invalid_password(self, setup):
        """
        Test Case: TC_LOGIN_003
        Verify login fails with invalid password
        
        Steps:
            1. Navigate to login page
            2. Enter valid username
            3. Enter invalid password
            4. Click login button
            5. Verify error message is displayed
        
        Expected Result: Login should fail with appropriate error message
        """
        driver, login_page = setup
        
        # Perform login with invalid password
        login_page.perform_login(Config.VALID_USERNAME, Config.INVALID_PASSWORD)
        
        # Verify login failure
        assert not login_page.is_login_successful(), "Login succeeded with invalid password"
        
        # Verify error message
        error_msg = login_page.get_error_message()
        assert error_msg is not None, "Error message not displayed"
        assert "password" in error_msg.lower() or "invalid" in error_msg.lower(), \
            f"Unexpected error message: {error_msg}"
        
        print(f"\n✅ Test Passed: Invalid password rejected - Error: {error_msg}")
    
    def test_empty_username(self, setup):
        """
        Test Case: TC_LOGIN_004
        Verify login fails with empty username field
        
        Steps:
            1. Navigate to login page
            2. Leave username field empty
            3. Enter valid password
            4. Click login button
            5. Verify validation or error
        
        Expected Result: Login should fail with validation error
        """
        driver, login_page = setup
        
        # Perform login with empty username
        login_page.perform_login("", Config.VALID_PASSWORD)
        
        # Verify login failure
        assert not login_page.is_login_successful(), "Login succeeded with empty username"
        
        # Verify still on login page or error shown
        assert login_page.is_on_login_page() or login_page.get_error_message() is not None, \
            "No validation for empty username"
        
        print("\n✅ Test Passed: Empty username validation working")
    
    def test_empty_password(self, setup):
        """
        Test Case: TC_LOGIN_005
        Verify login fails with empty password field
        
        Steps:
            1. Navigate to login page
            2. Enter valid username
            3. Leave password field empty
            4. Click login button
            5. Verify validation or error
        
        Expected Result: Login should fail with validation error
        """
        driver, login_page = setup
        
        # Perform login with empty password
        login_page.perform_login(Config.VALID_USERNAME, "")
        
        # Verify login failure
        assert not login_page.is_login_successful(), "Login succeeded with empty password"
        
        # Verify still on login page or error shown
        assert login_page.is_on_login_page() or login_page.get_error_message() is not None, \
            "No validation for empty password"
        
        print("\n✅ Test Passed: Empty password validation working")
    
    def test_empty_credentials(self, setup):
        """
        Test Case: TC_LOGIN_006
        Verify login fails with both fields empty
        
        Steps:
            1. Navigate to login page
            2. Leave both username and password empty
            3. Click login button
            4. Verify validation or error
        
        Expected Result: Login should fail with validation error
        """
        driver, login_page = setup
        
        # Perform login with empty credentials
        login_page.perform_login("", "")
        
        # Verify login failure
        assert not login_page.is_login_successful(), "Login succeeded with empty credentials"
        
        # Verify still on login page
        assert login_page.is_on_login_page(), "Not on login page after empty submission"
        
        print("\n✅ Test Passed: Empty credentials validation working")
    
    # ==================== DATA-DRIVEN TESTS ====================
    
    @pytest.mark.parametrize("test_data", Config.TEST_DATA)
    def test_login_with_multiple_credentials(self, setup, test_data):
        """
        Test Case: TC_LOGIN_007 (Data-Driven)
        Verify login with multiple sets of credentials
        
        This test demonstrates data-driven testing approach
        
        Args:
            test_data: Dictionary containing username, password, and expected result
        
        Expected Result: Login behavior should match expected result
        """
        driver, login_page = setup
        
        username = test_data["username"]
        password = test_data["password"]
        expected = test_data["expected"]
        
        # Perform login
        login_page.perform_login(username, password)
        
        # Verify based on expected result
        if expected == "success":
            assert login_page.is_login_successful(), \
                f"Login failed for valid credentials: {username}/{password}"
            print(f"\n✅ Data-Driven Test Passed: Login successful for {username}")
        else:
            assert not login_page.is_login_successful(), \
                f"Login succeeded for invalid credentials: {username}/{password}"
            print(f"\n✅ Data-Driven Test Passed: Login failed as expected for {username}")


# ==================== PYTEST HOOKS ====================

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook to make test result available to fixtures
    """
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)
