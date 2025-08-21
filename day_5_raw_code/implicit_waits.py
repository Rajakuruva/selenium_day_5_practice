from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.implicitly_wait(10)  # Applies globally

driver.get("https://www.w3schools.com/html/tryit.asp?filename=tryhtml_form_submit")
driver.switch_to.frame("iframeResult")

fname = driver.find_element(By.ID, "fname")  # waits up to 10s
fname.send_keys("Raja")

driver.quit()
