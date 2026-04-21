from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://powercrm.crm8.dynamics.com/main.aspx?appid=2a332e27-b9e3-ef11-be21-000d3af29543&pagetype=entitylist&etn=df_lead&viewid=0761717c-ef68-ef11-a670-000d3af2157d&viewType=1039")
driver.maximize_window()
driver.implicitly_wait(10)

driver.find_element(By.ID, "i0116").send_keys('tamanna.thakur@defactoinfotech.com')
time.sleep(3)
driver.find_element(By.XPATH, "//input[@type='submit']").click()
time.sleep(3)
driver.find_element(By.ID, "i0118").send_keys('Defacto%98765432100000%')
time.sleep(3)
driver.find_element(By.XPATH, "//input[@type='submit']").click()
time.sleep(3)  # Wait for login to process
driver.find_element(By.XPATH, "//span[contains(text(),'Leads')]").click()
time.sleep(3)
driver.find_element(By.XPATH, "//div[contains(text(),'Sign In')]").click()
time.sleep(3)
driver.find_element(By.XPATH, "//span[contains(text(),'New')]").click()
time.sleep(3)
driver.find_element(By.XPATH, "//input[@aria-label='Topic']").send_keys("Test AI Generated summary -1")
time.sleep(3)
driver.find_element(By.XPATH, "//input[@aria-label='First Name']").send_keys("shreya")
time.sleep(3)
driver.find_element(By.XPATH, "//input[@aria-label='Last Name']").send_keys("saini")
time.sleep(3)
driver.find_element(By.XPATH, "//input[@aria-label='Job Title']").send_keys("Associate Tester")
time.sleep(3)
driver.find_element(By.XPATH, "//input[@aria-label='Company ']").send_keys("Defacto Infotech")
time.sleep(3)
driver.find_element(By.XPATH, "//button[@aria-label='Save (CTRL+S)']").click()
time.sleep(10)
driver.find_element(By.XPATH, "//span[contains(text(),'Qualify')]").click()
time.sleep(5)
driver.find_element(By.XPATH, "//div[contains(text(),'Continue anyway')]").click()

# ValidateLoginElement = driver.find_element(By.CSS_SELECTOR, "div[class='xrm-attribute-value'] h2")
# if ValidateLoginElement.text == "Welcome Ashish Prop,":
#    print("Login test passed.")
# else:
#    print("Login test failed.")

# driver .quit()
