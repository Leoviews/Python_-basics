from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)

driver = webdriver.Chrome(options=chrome_options)

driver.get("https://secure-retreat-92358.herokuapp.com/")

fName= driver.find_element(By.NAME,value="fName")
fName.send_keys("Leo",Keys.ENTER)

lName= driver.find_element(By.NAME, value="lName")
lName.send_keys("Views",Keys.ENTER)

email = driver.find_element(By.NAME, value="email")
email.send_keys("ramrahim@gmail.com",Keys.ENTER)

button = driver.find_element(By.CSS_SELECTOR, value=".btn btn-lg btn-primary btn-block")
button.send_keys(Keys.ENTER)

driver.quit()