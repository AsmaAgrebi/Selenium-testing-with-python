import logging
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

# Set up logging to track actions
logging.basicConfig(
    filename="login_test.log",
    filemode="w",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Edge WebDriver path
edge_driver_path = r"C:\Users\idris\Downloads\Projects\Selenium_Testing\Selenium Python\msedgedriver.exe"
service = Service(edge_driver_path)

# List of accounts to test
accounts_to_test = [
    ("tomsmith", "SuperSecretPassword!"),
    ("user2", "password2")
]

# Start browser
browser = webdriver.Edge(service=service)

try:
    browser.get("https://the-internet.herokuapp.com/login")
    browser.maximize_window()
    
    wait = WebDriverWait(browser, 10)
    
    for username, password in accounts_to_test:
        logging.info(f"Starting login for account: {username}")
        
        # Wait for input fields
        user_input = wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="username"]')))
        pass_input = wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="password"]')))
        
        # Enter credentials
        for field, value in zip([user_input, pass_input], [username, password]):
            field.send_keys(value)
        logging.info("Credentials entered.")
        
        # Click login
        login_button = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="login"]/button')))
        login_button.click()
        logging.info("Login button clicked.")
        
        # Click logout
        logout_button = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="content"]/div/a')))
        logout_button.click()
        logging.info("Logout button clicked.")
        
        # Optional: clear fields for next account
        user_input.clear()
        pass_input.clear()

except TimeoutException as e:
    logging.error(f"Timeout occurred: {e}")
    browser.save_screenshot("timeout_error.png")
except NoSuchElementException as e:
    logging.error(f"Element missing: {e}")
    browser.save_screenshot("element_error.png")
except Exception as e:
    logging.error(f"Unexpected error: {e}")
    browser.save_screenshot("unexpected_error.png")
finally:
    browser.quit()
    logging.info("Browser closed.")
