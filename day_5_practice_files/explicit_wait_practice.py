from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get('https://www.w3schools.com/html/tryit.asp?filename=tryhtml_form_submit')
driver.switch_to.frame('iframeResult')

wait = WebDriverWait(driver, 10)
submit_btn = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='submit']")))
submit_btn.click()
driver.quit()