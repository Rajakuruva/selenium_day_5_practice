import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get('https://swisnl.github.io/jQuery-contextMenu/demo.html')

right_click_me_button = driver.find_element(By.CSS_SELECTOR, '.context-menu-one')
actions = ActionChains(driver)

actions.context_click(right_click_me_button).perform()

time.sleep(2)

driver.quit()
