#Test Case ID: TC_001
# Module: Login
# Test Scenario: Verify valid login
# Priority: High
# Automation Status: Automated
# Preconditions
# User should have valid credentials.
# Browser should be installed.
# Application URL should be accessible.
# Test Data
# Username: standard_user
#
# Password: secret_sauce
# Test Steps and Expected Results
# Step No	Test Step                 	     Expected Result
# 1	        Open browser	                 Browser should open successfully
# 2      	Navigate to SauceDemo website	 Login page should load
# 3     	Enter username                   standard_user	Username should be entered
# 4     	Enter password                   secret_sauce	Password should be entered
# 5     	Click Login button	             User should be redirected to Products page

# Final Expected Result
# User should successfully log in and the Products page should be displayed.


from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com/")

driver.find_element(By.ID,"user-name").send_keys("standard_user")
driver.find_element(By.ID,"password").send_keys("secret_sauce")
driver.find_element(By.ID,"login-button").click()

assert "inventory" in driver.current_url

driver.quit()
#test completed