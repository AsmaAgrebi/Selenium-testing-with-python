from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import os
import logging


# Edge WebDriver path
edge_driver_path = r"C:\Users\idris\Downloads\Projects\Selenium_Testing\Selenium Python\msedgedriver.exe"
service = Service(edge_driver_path)

# Configure logging
log_folder = edge_driver_path[:-16]+r"logs"
os.makedirs(log_folder, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filename=os.path.join(log_folder, "execution_logs.log"),
    filemode="w"
)

# User credentials
username = "tomsmith"
password = "SuperSecretPassword!"

# Start browser
driver = webdriver.Edge(service=service)

try:
    driver.get("https://the-internet.herokuapp.com/login")
    driver.maximize_window()
    
    wait = WebDriverWait(driver, 10)

    logging.info(f"Starting login for account: {username}")
    
    # Wait for input fields
    user_input = wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="username"]')))
    pass_input = wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="password"]')))
    
    # Enter credentials
    user_input.send_keys(username)
    pass_input.send_keys(password)
    logging.info("Credentials entered.")
    
    # Click login
    login_button = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="login"]/button')))
    login_button.click()
    logging.info("Login button clicked.")
    driver.save_screenshot(os.path.join(log_folder, "login.png"))

    
    # Click logout
    logout_button = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="content"]/div/a')))
    logout_button.click()
    logging.info("Logout button clicked.")
    driver.save_screenshot(os.path.join(log_folder, "logout.png"))


except TimeoutException as e:
    logging.error(f"Timeout occurred: {e}")
    driver.save_screenshot(os.path.join(log_folder, "timeout_error.png"))
except NoSuchElementException as e:
    logging.error(f"Element missing: {e}")
    driver.save_screenshot(os.path.join(log_folder, "element_error.png"))
except Exception as e:
    logging.error(f"Unexpected error: {e}")
    driver.save_screenshot(os.path.join(log_folder, "unexpected_error.png"))
finally:
    driver.quit()
    logging.info("Driver closed!")
