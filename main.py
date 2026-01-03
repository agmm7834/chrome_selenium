from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://google.com")

input("Brauzerni yopish uchun Enter bosing...")
driver.quit()

