
from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from time import sleep,time
#chrome drive setup
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)

driver = webdriver.Chrome(options=chrome_options)

driver.get("https://ozh.github.io/cookieclicker/")

big_cookie = driver.find_element(By.ID,value='cookieAnchor')


#wait for the page to load just in case
sleep(3)

# initial language popup
print("looking for language selection")
try:
    #selecting english language
    language_button = driver.find_element(By.ID, value="langSelect-EN")
    print("Found language button, clicking......")
    language_button.click()
    sleep(3)
except NoSuchElementException:
    print("Language selection not found")

#wait to settle down things
sleep(2)


#find big cookie to click on
cookie = driver.find_element(By.ID,value='bigCookie')

#get all store items (0-17)
item_ids = [f"product{i}" for i in range(18)]


#set timers
wait_time = 5
timeout = time() + wait_time # to check for purchases every 5 seconds
five_min = time() + 60*5 # run for 5 minutes

while True:
    cookie.click()

    #Every 5 seconds, try to buy the most expensive item we can afford
    if time() > timeout:

        try:
            #Get current cookie count
            cookies_element = driver.find_element(By.ID, value="cookies")
            cookie_text = cookies_element.text

            #Extract numbers from a text like "123 cookies"
            cookie_count = int(cookie_text.split()[0].replace(",",""))

            #find all the available products in the store
            products = driver.find_elements(By.CSS_SELECTOR, value="div[id^='product']")

            #Find the most expensive item we can afford
            best_item = None

            for product in reversed(products): # start form the most expensive (bottom of the list)
                #check if item is available and affordable(enabled class)
                if "enabled" in product.get_attribute("class"):
                    best_item = product
                    break


            # buy the best item if found
            if best_item:
                best_item.click()
                print(f"Bought item:{best_item.get_attribute('id')}")

        except(NoSuchElementException,ValueError):
            print("Couldn't find cookie count or items")

        #reset timer
        timeout = time() + wait_time


    if time() > five_min:
        try:
            cookies_element = driver.find_element(By.ID,value="cookies")
            print(f"Final result:{cookies_element.text}")

        except NoSuchElementException:
            print("Couldn't get final cookie count")

        break


