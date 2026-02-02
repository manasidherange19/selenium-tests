from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import random

options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)

# Open Laravel login page
driver.get("http://da.adlynk.in")
time.sleep(3)

# Since this page uses mobile/OTP, we simulate login inputs
mobile_input = driver.find_element(By.XPATH, "//input[@type='text' or @type='tel']")
mobile_input.send_keys("9" + str(random.randint(100000000, 999999999)))

time.sleep(2)

# Click Get OTP button (optional)
try:
    driver.find_element(By.XPATH, "//button").click()
except:
    pass

time.sleep(5)
driver.quit()
