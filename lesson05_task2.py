from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep


driver = webdriver.Chrome()
driver.get("http://uitestingplayground.com/dynamicid")


button = driver.find_element(
    By.XPATH, "//button[text()="
    "'Button with Dynamic ID']"
)
button.click()


print("Good!")

sleep(10)
driver.quit()
