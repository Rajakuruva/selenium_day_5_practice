from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get('https://www.w3schools.com/html/tryit.asp?filename=tryhtml_form_submit')
driver.implicitly_wait(10)

driver.switch_to.frame('iframeResult')
first_name_field = driver.find_element(By.ID, 'fname')
first_name_field.clear()
first_name_field.send_keys('Raja')

driver.quit()