import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get('https://www.w3schools.com/tags/tryit.asp?filename=tryhtml_select')

driver.switch_to.frame("iframeResult")

drop_down_options = Select(driver.find_element(By.ID, 'cars'))

drop_down_options.select_by_index(0)
time.sleep(2)

drop_down_options.select_by_visible_text('Saab')
time.sleep(2)

drop_down_options.select_by_value('audi')
time.sleep(2)

driver.quit()