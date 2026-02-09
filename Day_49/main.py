
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
import os
import time
from selenium.common.exceptions import TimeoutException, NoSuchElementException


###########################setting  chrome profile and Navigation

#creating Chrome Profile and create acount manually

ACCOUNT_EMAIL = "angela@test.com"
ACCOUNT_PASSWORD = "superSecretTestPassword"
GYM_URL = "https://appbrewery.github.io/gym/"

chrome_options = webdriver.ChromeOptions()
#keep the browser open if the script finishes or crashes

chrome_options.add_experimental_option("detach", True)
#create a folder for chrome profile Selenium will use every time

user_data_dir =os.path.join(os.getcwd(),"chrome_profile")
#include double -- for command line argument to chrome

chrome_options.add_argument(f"--user-data-dir={user_data_dir}")
driver = webdriver.Chrome(options=chrome_options)

# navigate to the site
driver.get(GYM_URL)

################### Automated Login
#alternate to using time.sleep(2) using wait object
wait =WebDriverWait(driver,2)

#click on login page
login_btn = wait.until(ec.element_to_be_clickable((By.ID,"login-button")))
login_btn.click()

#fill in the login form

email_input = wait.until(ec.presence_of_element_located((By.ID,"email-input")))
email_input.clear()
email_input.send_keys(ACCOUNT_EMAIL)

password_input = driver.find_element(By.ID,"password-input")
password_input.clear()
password_input.send_keys(ACCOUNT_PASSWORD)

#click login
submit_btn = driver.find_element(By.ID, "submit-button")
submit_btn.click()

#wait for schedule page to load
wait.until(ec.presence_of_element_located((By.ID,"schedule-page")))

