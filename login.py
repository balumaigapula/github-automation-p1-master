from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import logindata

# Chrome options
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

# Launch browser
driver = webdriver.Chrome(options=options)

# Open GitHub
driver.get("https://github.com")
time.sleep(2)

# Click Sign In
driver.find_element(By.LINK_TEXT, "Sign in").click()
time.sleep(2)

# Enter Username
driver.find_element(By.NAME, "login").send_keys(logindata.USERNAME)
time.sleep(1)

# Enter Password
driver.find_element(By.NAME, "password").send_keys(logindata.PASSWORD)
time.sleep(1)

# Click Sign In button
driver.find_element(By.NAME, "commit").click()

# Wait to observe result
time.sleep(5)

# Close browser
driver.quit()