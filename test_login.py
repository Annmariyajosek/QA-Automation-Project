from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

def run_test():
    print("--- Starting Headless Selenium Test ---")
    
    # 1. Setup Chrome Options for Cloud Execution
    chrome_options = Options()
    chrome_options.add_argument("--headless=new") # Runs without a GUI
    chrome_options.add_argument("--no-sandbox")    # Required for Linux containers
    chrome_options.add_argument("--disable-dev-shm-usage") # Prevents memory crashes
    chrome_options.add_argument("--window-size=1920,1080")

    # 2. Initialize the Driver
    driver = webdriver.Chrome(options=chrome_options)

    try:
        # 3. Navigate to the website
        print("Opening SauceDemo...")
        driver.get("https://www.saucedemo.com/")
        
        # 4. Perform Login Actions
        print("Entering credentials...")
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        # 5. Validation
        time.sleep(2) 
        if "inventory.html" in driver.current_url:
            print("✅ SUCCESS: Login was successful in Headless Mode!")
        else:
            print(f"❌ FAILED: Current URL is {driver.current_url}")

    except Exception as e:
        print(f"⚠️ Error occurred: {e}")

    finally:
        # 6. Close the browser
        driver.quit()
        print("--- Test Finished ---")

if __name__ == "__main__":
    run_test()
