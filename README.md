# 🚀 Selenium Login Automation Testing Framework

[![Selenium Tests](https://github.com/YOUR_USERNAME/Selenium-Login-Automation/actions/workflows/selenium-tests.yml/badge.svg)](https://github.com/YOUR_USERNAME/Selenium-Login-Automation/actions)
[![Python Version](https://img.shields.io/badge/python-3.9%2B-blue)](https://www.python.org/downloads/)
[![Selenium](https://img.shields.io/badge/selenium-4.16.0-green)](https://www.selenium.dev/)
[![PyTest](https://img.shields.io/badge/pytest-7.4.3-orange)](https://pytest.org/)

> **A professional-grade automation testing framework designed for SDET-I roles**  
> Demonstrates best practices in test automation using Selenium WebDriver, Python, and PyTest

---

## 📋 Table of Contents

- [Project Overview](#-project-overview)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Running Tests](#-running-tests)
- [Test Cases](#-test-cases)
- [Reports](#-reports)
- [CI/CD Integration](#-cicd-integration)
- [Best Practices](#-best-practices)
- [Contributing](#-contributing)

---

## 🎯 Project Overview

This project is a **complete automation testing framework** built specifically for **SDET-I internship/job roles**. It demonstrates:

- ✅ **Page Object Model (POM)** design pattern
- ✅ **Data-Driven Testing** approach
- ✅ **PyTest framework** with fixtures and hooks
- ✅ **Explicit waits** for robust test execution
- ✅ **HTML test reports** generation
- ✅ **Screenshot capture** on test failures
- ✅ **CI/CD ready** with GitHub Actions
- ✅ **Professional project structure**

### 🎓 Perfect For:

- SDET interview preparation
- Portfolio projects for QA automation roles
- Learning Selenium WebDriver with Python
- Understanding test automation frameworks

---

## ✨ Features

### 🔐 Login Test Automation

- ✅ Valid login credentials test
- ❌ Invalid username validation
- ❌ Invalid password validation
- ❌ Empty username field validation
- ❌ Empty password field validation
- ❌ Both fields empty validation
- 🔁 Data-driven testing with multiple credential sets

### 🏗️ Framework Features

- **Page Object Model (POM)**: Separates test logic from page elements
- **Reusable Components**: Browser factory, configuration management
- **Explicit Waits**: Ensures stable test execution
- **Screenshot on Failure**: Automatic capture for debugging
- **HTML Reports**: Beautiful, detailed test execution reports
- **Cross-Browser Support**: Chrome and Firefox (extensible)
- **Headless Mode**: For CI/CD environments

---

## 🛠️ Tech Stack

| Technology | Version | Purpose |
|------------|---------|---------|
| **Python** | 3.9+ | Programming language |
| **Selenium WebDriver** | 4.16.0 | Browser automation |
| **PyTest** | 7.4.3 | Testing framework |
| **WebDriver Manager** | 4.0.1 | Automatic driver management |
| **pytest-html** | 4.1.1 | HTML report generation |

---

## 📁 Project Structure

```
Selenium-Login-Automation/
│
├── .github/
│   └── workflows/
│       └── selenium-tests.yml      # GitHub Actions CI/CD workflow
│
├── pages/
│   └── login_page.py               # Login Page Object Model
│
├── tests/
│   └── test_login.py               # Login test cases
│
├── utils/
│   └── config.py                   # Configuration & Browser Factory
│
├── reports/                        # Test reports & screenshots
│   ├── test_report.html
│   └── *.png (screenshots)
│
├── .gitignore                      # Git ignore file
├── pytest.ini                      # PyTest configuration
├── requirements.txt                # Python dependencies
├── run_tests.sh                    # Test execution script (Linux/Mac)
├── run_tests.ps1                   # Test execution script (Windows)
└── README.md                       # This file
```

---

## 📥 Installation

### Prerequisites

- **Python 3.9 or higher** installed
- **pip** package manager
- **Google Chrome** or **Firefox** browser
- **Git** (for cloning the repository)

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Selenium-Login-Automation.git
cd Selenium-Login-Automation
```

### Step 2: Create Virtual Environment (Recommended)

**Windows:**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Selenium WebDriver
- PyTest and plugins
- WebDriver Manager (auto-manages browser drivers)
- HTML report generators

---

## 🚀 Running Tests

### Method 1: Using Test Scripts (Recommended)

**Windows:**
```powershell
.\run_tests.ps1
```

**Linux/Mac:**
```bash
chmod +x run_tests.sh
./run_tests.sh
```

### Method 2: Direct PyTest Commands

**Run all tests:**
```bash
pytest tests/
```

**Run with HTML report:**
```bash
pytest tests/ --html=reports/test_report.html --self-contained-html
```

**Run specific test:**
```bash
pytest tests/test_login.py::TestLogin::test_valid_login -v
```

**Run in headless mode:**
```bash
set HEADLESS=true
pytest tests/
```

**Run with different browser:**
```bash
set BROWSER=firefox
pytest tests/
```

### Method 3: Using Python

```bash
python -m pytest tests/
```

---

## 🧪 Test Cases

| Test ID | Test Case | Description | Expected Result |
|---------|-----------|-------------|-----------------|
| TC_LOGIN_001 | Valid Login | Login with correct credentials | ✅ Login successful |
| TC_LOGIN_002 | Invalid Username | Login with wrong username | ❌ Error message displayed |
| TC_LOGIN_003 | Invalid Password | Login with wrong password | ❌ Error message displayed |
| TC_LOGIN_004 | Empty Username | Submit with empty username | ❌ Validation error |
| TC_LOGIN_005 | Empty Password | Submit with empty password | ❌ Validation error |
| TC_LOGIN_006 | Empty Credentials | Submit with both fields empty | ❌ Validation error |
| TC_LOGIN_007 | Data-Driven Test | Multiple credential combinations | ✅/❌ Based on data |

### 📊 Test Coverage

- **Positive Testing**: Valid login scenarios
- **Negative Testing**: Invalid credentials, empty fields
- **Boundary Testing**: Edge cases with empty values
- **Data-Driven Testing**: Parameterized test execution

---

## 📊 Reports

### HTML Test Report

After running tests, open the HTML report:

```
reports/test_report.html
```

**Report includes:**
- ✅ Test execution summary
- ⏱️ Execution time for each test
- 📝 Detailed test steps and assertions
- ❌ Failure details with stack traces
- 📸 Screenshots (on failure)

### Screenshots

Failed tests automatically capture screenshots saved in:
```
reports/[test_name]_[timestamp]_FAILED.png
```

### Sample Output

```
=========================================
  Selenium Login Automation Framework
  Test Execution Started
=========================================

Running tests...

tests/test_login.py::TestLogin::test_valid_login PASSED
✅ Test Passed: Valid login successful

tests/test_login.py::TestLogin::test_invalid_username PASSED
✅ Test Passed: Invalid username rejected

tests/test_login.py::TestLogin::test_invalid_password PASSED
✅ Test Passed: Invalid password rejected

=========================================
  ✅ All Tests Passed!
=========================================

📊 Test report generated: reports/test_report.html
```

---

## 🔄 CI/CD Integration

### GitHub Actions

This project includes a **GitHub Actions workflow** that automatically runs tests on every push.

**Features:**
- ✅ Runs on multiple Python versions (3.9, 3.10, 3.11)
- ✅ Executes in headless mode
- ✅ Uploads test reports as artifacts
- ✅ Captures screenshots on failure
- ✅ Provides test summary in PR comments

**Workflow file:** `.github/workflows/selenium-tests.yml`

### Setting Up CI/CD

1. Push your code to GitHub
2. GitHub Actions will automatically trigger
3. View results in the "Actions" tab
4. Download test reports from artifacts

### Manual Trigger

You can manually trigger the workflow from GitHub Actions UI.

---

## 🎓 Best Practices Demonstrated

### 1. **Page Object Model (POM)**
- Separates page elements from test logic
- Improves maintainability and reusability
- Reduces code duplication

### 2. **Explicit Waits**
- Uses `WebDriverWait` for dynamic elements
- Prevents flaky tests
- Better than implicit waits or `time.sleep()`

### 3. **Configuration Management**
- Centralized configuration in `config.py`
- Environment-based settings
- Easy to modify test parameters

### 4. **Test Fixtures**
- PyTest fixtures for setup/teardown
- Automatic browser cleanup
- Screenshot capture on failure

### 5. **Data-Driven Testing**
- Parameterized tests with `@pytest.mark.parametrize`
- Test multiple scenarios with single test method
- Improves test coverage

### 6. **Reporting**
- HTML reports for stakeholders
- Screenshots for debugging
- Detailed execution logs

### 7. **Version Control**
- Proper `.gitignore` configuration
- Clean repository structure
- CI/CD integration

---

## 🔧 Configuration

### Environment Variables

You can configure the framework using environment variables:

```bash
# Browser selection (chrome/firefox)
export BROWSER=chrome

# Headless mode (true/false)
export HEADLESS=true
```

### Modifying Test Data

Edit `utils/config.py` to modify:
- Application URL
- Valid/Invalid credentials
- Test data sets
- Timeout values

---

## 🐛 Troubleshooting

### Issue: ChromeDriver not found

**Solution:** The framework uses `webdriver-manager` which automatically downloads the correct driver. Ensure you have internet connectivity during first run.

### Issue: Tests failing due to timeouts

**Solution:** Increase timeout values in `utils/config.py`:
```python
EXPLICIT_WAIT = 20  # Increase from 10 to 20
```

### Issue: Browser not opening

**Solution:** 
1. Verify Chrome/Firefox is installed
2. Try running in headless mode: `set HEADLESS=true`
3. Check browser version compatibility

---

## 📚 Learning Resources

- [Selenium Documentation](https://www.selenium.dev/documentation/)
- [PyTest Documentation](https://docs.pytest.org/)
- [Page Object Model Pattern](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/)
- [Python Selenium Tutorial](https://selenium-python.readthedocs.io/)

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👤 Author

**Your Name**
- GitHub: [@YOUR_USERNAME](https://github.com/YOUR_USERNAME)
- LinkedIn: [Your LinkedIn](https://linkedin.com/in/YOUR_PROFILE)
- Email: your.email@example.com

---

## 🌟 Show Your Support

If this project helped you, please give it a ⭐️!

---

## 📞 Contact

For questions or feedback, please open an issue on GitHub.

---

## 🎯 Next Steps / Roadmap

- [ ] Add API testing integration
- [ ] Implement Allure reporting
- [ ] Add database validation
- [ ] Cross-browser testing (Safari, Edge)
- [ ] Mobile browser testing
- [ ] Performance testing integration
- [ ] Docker containerization

---

**Happy Testing! 🚀**
