from timeit import Timer
from selenium import webdriver
driver = webdriver.Chrome()
driver.get("https://www.google.com")
time.sleep(30)
driver.get("https://www.geeksforgeeks.org")
driver.back()
driver.forward()
driver.refresh()
driver.quit()
