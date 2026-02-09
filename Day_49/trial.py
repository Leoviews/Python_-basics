from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from time import sleep,time
#chrome drive setup
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)

driver = webdriver.Chrome(options=chrome_options)

driver.get("https://appbrewery.github.io/gym/")

join_button = driver.find_element(By.CSS_SELECTOR,value='.Home_heroButton__3eeI3')
join_button.click()

username="student@test.com"
password="password123"

email_input= driver.find_element(By.ID, value="email-input")
email_input.send_keys(username,Keys.ENTER)

password_input = driver.find_element(By.ID, value="password-input")
password_input.send_keys(password,Keys.ENTER)

book_but = driver.find_element(By.ID, value="book-button-spin-2025-09-01-1800")
print(book_but.text)
book_but.click()

