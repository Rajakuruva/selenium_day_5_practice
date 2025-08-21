from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.w3schools.com/html/tryit.asp?filename=tryhtml_form_submit")
driver.switch_to.frame("iframeResult")

wait = WebDriverWait(driver, 10)  # max 10 sec
fname = wait.until(EC.presence_of_element_located((By.ID, "fname")))
fname.send_keys("Raja")

submit = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@type='submit']")))
submit.click()

driver.quit()
