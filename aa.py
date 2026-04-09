import os
import logging
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

# --- Configure logging ---
log_folder = r"C:\Users\idris\Downloads\Projects\Selenium_Testing\Selenium Python\logs"
os.makedirs(log_folder, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filename=os.path.join(log_folder, "login_test.log"),
    filemode="w"
)

# --- Path to Microsoft Edge WebDriver ---
service = Service(r"C:\Users\idris\Downloads\Projects\Selenium_Testing\Selenium Python\msedgedriver.exe")

# --- Accounts to test ---
accounts = [
    ("wrong_user", "wrong_password"),
    ("tomsmith", "SuperSecretPassword!")
]

# --- Create Edge browser instance ---
driver = webdriver.Edge(service=service)

try:
    driver.get("https://the-internet.herokuapp.com/login")
    driver.maximize_window()

    wait = WebDriverWait(driver, 10)

    for username, password in accounts:
        logging.info(f"Logging in with account: {username}")

        # Wait for username and password fields
        username_field = wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="username"]')))
        password_field = wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="password"]')))

        # Enter credentials using Pythonic list comprehension
        [field.send_keys(value) for field, value in zip([username_field, password_field], [username, password])]
        logging.info("Entered username and password.")

        # Click login button
        login_button = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="login"]/button')))
        login_button.click()
        logging.info("Clicked login button.")

        # Check if login succeeded
        try:
            success_msg = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.flash.success")))
            logging.info(f"Login successful for account: {username}")

            # Click logout
            logout_button = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="content"]/div/a')))
            logout_button.click()
            logging.info("Logout button clicked.")

        except TimeoutException:
            # Login failed
            error_msg = driver.find_element(By.CSS_SELECTOR, "div.flash.error").text
            logging.warning(f"Login failed for account {username}: {error_msg}")
            screenshot_path = os.path.join(log_folder, f"{username}_login_failed.png")
            driver.save_screenshot(screenshot_path)
            logging.info(f"Screenshot saved at: {screenshot_path}")

        # Clear input fields for the next account
        username_field.clear()
        password_field.clear()

except TimeoutException as te:
    logging.error(f"Timeout occurred: {te}")
    screenshot_path = os.path.join(log_folder, "timeout_error.png")
    driver.save_screenshot(screenshot_path)
except NoSuchElementException as ne:
    logging.error(f"Element not found: {ne}")
    screenshot_path = os.path.join(log_folder, "element_not_found.png")
    driver.save_screenshot(screenshot_path)
except Exception as e:
    logging.error(f"Unexpected error: {e}")
    screenshot_path = os.path.join(log_folder, "unexpected_error.png")
    driver.save_screenshot(screenshot_path)
finally:
    driver.quit()
    logging.info("Browser closed.")
