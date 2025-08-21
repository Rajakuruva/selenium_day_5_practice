import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://swisnl.github.io/jQuery-contextMenu/demo.html")

btn = driver.find_element(By.CSS_SELECTOR, ".context-menu-one")
actions = ActionChains(driver)

# Right click (context click)
actions.context_click(btn).perform()
time.sleep(2)

driver.quit()
