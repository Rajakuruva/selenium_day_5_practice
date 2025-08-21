import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.w3schools.com/tags/tryit.asp?filename=tryhtml_select")

driver.switch_to.frame("iframeResult")

dropdown = Select(driver.find_element(By.ID, "cars"))

# Select by visible text
dropdown.select_by_visible_text("Saab")
time.sleep(1)

# Select by value
dropdown.select_by_value("audi")
time.sleep(1)

# Select by index
dropdown.select_by_index(0)  # Volvo
time.sleep(1)

driver.quit()
