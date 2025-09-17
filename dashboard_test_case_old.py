import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException

class VentureIntelligenceLoginTest(unittest.TestCase):
    # Class-level variables to maintain session
    driver = None
    is_logged_in = False
    
    @classmethod
    def setUpClass(cls):
        """Set up the test environment once for all tests"""
        # Configure Chrome options
        chrome_options = Options()
        # Uncomment the next line to run headless (without opening browser window)
        # chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        # Initialize the Chrome driver once for all tests
        cls.driver = webdriver.Chrome(options=chrome_options)
        cls.driver.maximize_window()
        cls.driver.implicitly_wait(10)
        
        # Test data
        cls.login_url = "https://www.ventureintelligence.com/login"
        cls.dashboard_url = "https://www.ventureintelligence.com/dashboard"
        cls.email = "faizalmohamed.vi@gmail.com"
        cls.password = "Faizal@123#"  # Replace with actual password
    
    @classmethod
    def tearDownClass(cls):
        """Clean up after all tests"""
        if cls.driver:
            cls.driver.quit()
    
    def ensure_logged_in(self):
        """Ensure user is logged in, login if not"""
        try:
            # Check if we're already logged in by trying to access dashboard
            current_url = self.driver.current_url
            if self.dashboard_url not in current_url:
                # Try to navigate to dashboard to check if we're logged in
                self.driver.get(self.dashboard_url)
                time.sleep(3)  # Wait for potential redirect
                
                # If we get redirected to login, we need to login
                if "login" in self.driver.current_url.lower():
                    print("🔄 Session expired, logging in again...")
                    self.perform_login()
                else:
                    print("✓ Already logged in, session active")
                    self.__class__.is_logged_in = True
            else:
                print("✓ Already on dashboard, session active")
                self.__class__.is_logged_in = True
        except Exception as e:
            print(f"🔄 Error checking login status, attempting login: {str(e)}")
            self.perform_login()
    
    def perform_login(self):
        """Perform the actual login process"""
        try:
            # Navigate to login page
            print("🔑 Performing login...")
            self.driver.get(self.login_url)
            
            # Wait for and find email field
            email_field = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.ID, "email"))
            )
            
            # Clear and enter email
            email_field.clear()
            email_field.send_keys(self.email)
            
            # Find and fill password field
            password_field = self.driver.find_element(By.ID, "password")
            password_field.clear()
            password_field.send_keys(self.password)
            
            # Find and click submit button
            submit_button = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit'].w-full.flex.justify-center")
            submit_button.click()
            
            # Wait for navigation to dashboard
            WebDriverWait(self.driver, 15).until(
                lambda driver: self.dashboard_url in driver.current_url
            )
            
            self.__class__.is_logged_in = True
            print("✅ Login successful")
            
        except Exception as e:
            print(f"❌ Login failed: {str(e)}")
            self.__class__.is_logged_in = False
            raise
    
    def test_invalid_login(self):
        """Test case for invalid login credentials"""
        try:
            print("\n" + "="*50)
            print("TEST: Invalid Login Credentials")
            print("="*50)
            
            # Navigate to login page
            self.driver.get(self.login_url)

            # Enter invalid credentials
            email_field = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.ID, "email"))
            )
            email_field.clear()
            email_field.send_keys("invalid@email.com")

            password_field = self.driver.find_element(By.ID, "password")
            password_field.clear()
            password_field.send_keys("wrongpassword")

            # Use the same submit button selector as successful login
            submit_button = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit'].w-full.flex.justify-center")
            submit_button.click()

            # Wait a bit for any error messages or redirect
            time.sleep(3)

            # Should not be redirected to dashboard
            current_url = self.driver.current_url
            self.assertNotEqual(current_url, self.dashboard_url,
                               "Should not be redirected to dashboard with invalid credentials")

            print("✅ TEST PASSED: Invalid login correctly rejected")

        except Exception as e:
            print(f"❌ TEST FAILED: {str(e)}")
            self.fail(f"Invalid login test failed: {str(e)}")
    
    def test_successful_login(self):
        """Test case for successful login"""
        try:
            print("\n" + "="*50)
            print("TEST: Successful Login")
            print("="*50)
            
            # Perform login
            self.perform_login()
            
            # Verify successful login
            current_url = self.driver.current_url
            self.assertEqual(current_url, self.dashboard_url, 
                           f"Expected to be redirected to {self.dashboard_url}, but current URL is {current_url}")
            
            print("✅ TEST PASSED: Successfully logged in and redirected to dashboard")
            
        except TimeoutException as e:
            print(f"❌ TEST FAILED: Timeout occurred - {str(e)}")
            print(f"Current URL: {self.driver.current_url}")
            self.fail(f"Login test failed due to timeout: {str(e)}")
            
        except NoSuchElementException as e:
            print(f"❌ TEST FAILED: Element not found - {str(e)}")
            self.fail(f"Login test failed - element not found: {str(e)}")
            
        except AssertionError as e:
            print(f"❌ TEST FAILED: Assertion error - {str(e)}")
            print(f"Current URL: {self.driver.current_url}")
            raise
            
        except Exception as e:
            print(f"❌ TEST FAILED: Unexpected error - {str(e)}")
            print(f"Current URL: {self.driver.current_url}")
            self.fail(f"Login test failed with unexpected error: {str(e)}")
    
    def test_dashboard_sections(self):
        """Test case to verify dashboard sections and their values (Original test)"""
        try:
            print("\n" + "="*50)
            print("TEST: Dashboard Sections (Original)")
            print("="*50)
            
            # Ensure we're logged in before testing dashboard
            self.ensure_logged_in()
            
            # Navigate to dashboard (should already be there, but just to be sure)
            print("Step 1: Navigating to dashboard page...")
            self.driver.get(self.dashboard_url)
            
            # Wait a moment for the page to load
            time.sleep(2)
            
            # Check if we got redirected back to login
            if "login" in self.driver.current_url.lower():
                print("🔄 Got redirected to login, attempting to login again...")
                self.perform_login()
                self.driver.get(self.dashboard_url)
                time.sleep(2)

            # List of section widths to check
            section_widths = ["30%", "22%", "22%", "13%"]
            found_all = True
            
            for width in section_widths:
                section_selector = f"div.bg-white.rounded-md.border.border-gray-200.p-3.flex-none.w-[{width}]"
                try:
                    section = WebDriverWait(self.driver, 10).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, section_selector))
                    )
                    # Find the nested value class
                    label_elem = section.find_element(By.CSS_SELECTOR, "div > div > div > div.text-[13px].leading-[16px].text-[#2B2A29].mb-1")
                    value_elem = section.find_element(By.CSS_SELECTOR, "div > div > div > div.text-[16px].leading-[23px].font-bold.text-[#A5711A]")
                    label_text = label_elem.text.strip()
                    value_text = value_elem.text.strip()
                    
                    if label_text and value_text:
                        print(f"Section [{width}]: {label_text} -> {value_text}")
                    else:
                        print(f"❌ TEST FAILED: Section [{width}] missing label or value.")
                        found_all = False
                        
                except Exception as e:
                    print(f"❌ TEST FAILED: Section [{width}] not found or missing required elements. {str(e)}")
                    found_all = False
            
            self.assertTrue(found_all, "One or more dashboard sections missing label or value.")
            
            if found_all:
                print("✅ TEST PASSED: All dashboard sections found with required values.")
                
        except Exception as e:
            print(f"❌ TEST FAILED: Unexpected error in dashboard section test - {str(e)}")
            print(f"Current URL: {self.driver.current_url}")
            self.fail(f"Dashboard section test failed: {str(e)}")

    def test_all_time_figures_sections(self):
        """Test case to verify ALL TIME FIGURES dashboard sections and their values (New comprehensive test)"""
        try:
            print("\n" + "="*60)
            print("TEST: Dashboard All Time Figures Sections")
            print("="*60)
            
            # Ensure we're logged in before testing dashboard
            self.ensure_logged_in()
            
            # Navigate to dashboard
            print("Step 1: Navigating to dashboard page...")
            self.driver.get(self.dashboard_url)
            
            # Wait for page to load completely
            time.sleep(3)
            
            # Check if we got redirected back to login
            if "login" in self.driver.current_url.lower():
                print("🔄 Got redirected to login, attempting to login again...")
                self.perform_login()
                self.driver.get(self.dashboard_url)
                time.sleep(3)
            
            print("Step 2: Checking all dashboard sections...")
            
            # Get all sections with the base class structure
            all_sections = self.driver.find_elements(
                By.CSS_SELECTOR, 
                "section.bg-white.rounded-md.border.border-gray-200.p-3.flex-none"
            )
            
            print(f"Found {len(all_sections)} total sections")
            
            # Define the expected widths in order
            expected_widths = ["w-[30%]", "w-[22%]", "w-[22%]", "w-[13%]"]
            section_descriptions = [
                "First Section (30% width)",
                "Second Section (22% width)", 
                "Third Section (22% width)",
                "Fourth Section (13% width)"
            ]
            
            all_sections_valid = True
            sections_found = 0
            
            # Filter sections by their width classes
            for i, expected_width in enumerate(expected_widths):
                description = section_descriptions[i]
                
                try:
                    # Find section with specific width
                    matching_sections = []
                    for section in all_sections:
                        class_attr = section.get_attribute("class")
                        if expected_width in class_attr:
                            matching_sections.append(section)
                    
                    # For 22% width sections, we need to handle multiple matches
                    if expected_width == "w-[22%]":
                        if i == 1:  # Second section (first 22% section)
                            section = matching_sections[0] if len(matching_sections) > 0 else None
                        elif i == 2:  # Third section (second 22% section)
                            section = matching_sections[1] if len(matching_sections) > 1 else None
                    else:
                        section = matching_sections[0] if len(matching_sections) > 0 else None
                    
                    if not section:
                        print(f"   ❌ NOT FOUND: {description} - No section with {expected_width} found")
                        all_sections_valid = False
                        continue
                    
                    sections_found += 1
                    print(f"\n📊 {description}:")
                    
                    # Look for the label element with text-[13px] class
                    label_elem = None
                    label_text = ""
                    
                    # Try different approaches to find the label
                    label_selectors = [
                        "div[class*='text-[13px]'][class*='leading-[16px]'][class*='text-[#2B2A29]'][class*='mb-1']",
                        "div[class*='text-[13px]']",
                        ".text-\\[13px\\]",
                        "*[class*='text-[13px]']"
                    ]
                    
                    for selector in label_selectors:
                        try:
                            label_elem = section.find_element(By.CSS_SELECTOR, selector)
                            label_text = label_elem.text.strip()
                            if label_text:
                                break
                        except NoSuchElementException:
                            continue
                    
                    # If still no label found, try XPath approach
                    if not label_text:
                        try:
                            label_elem = section.find_element(By.XPATH, ".//div[contains(@class, 'text-[13px]')]")
                            label_text = label_elem.text.strip()
                        except:
                            pass
                    
                    # Look for the value element with font-bold and text-[16px]
                    value_elem = None
                    value_text = ""
                    
                    # Try different approaches to find the value
                    value_selectors = [
                        "div[class*='text-[16px]'][class*='font-bold'][class*='text-[#A5711A]']",
                        "div[class*='font-bold'][class*='text-[16px]']",
                        "div[class*='font-bold']",
                        "*[class*='font-bold']"
                    ]
                    
                    for selector in value_selectors:
                        try:
                            value_elem = section.find_element(By.CSS_SELECTOR, selector)
                            value_text = value_elem.text.strip()
                            if value_text:
                                break
                        except NoSuchElementException:
                            continue
                    
                    # If still no value found, try XPath approach
                    if not value_text:
                        try:
                            value_elem = section.find_element(By.XPATH, ".//div[contains(@class, 'font-bold')]")
                            value_text = value_elem.text.strip()
                        except:
                            pass
                    
                    # Check if both label and value are present
                    if label_text and value_text:
                        print(f"   ✅ Label: {label_text}")
                        print(f"   ✅ Value: {value_text}")
                        print(f"   📈 Complete: {label_text} -> {value_text}")
                    else:
                        print(f"   ❌ FAILED: Missing data in {description}")
                        if not label_text:
                            print(f"   ❌ Missing Label")
                        if not value_text:
                            print(f"   ❌ Missing Value")
                        all_sections_valid = False
                        
                        # Debug: Print the section HTML for troubleshooting
                        try:
                            print(f"   🔍 Section HTML snippet: {section.get_attribute('outerHTML')[:300]}...")
                        except:
                            pass
                    
                except Exception as e:
                    print(f"   ❌ ERROR: {description} - {str(e)}")
                    all_sections_valid = False
            
            # Final assessment
            print(f"\n" + "="*60)
            print("SECTION SUMMARY")
            print("="*60)
            print(f"Sections Found: {sections_found}/4")
            print(f"All Sections Valid: {'Yes' if all_sections_valid else 'No'}")
            
            # Assert the test result
            self.assertTrue(all_sections_valid, 
                          f"Dashboard sections validation failed. Found {sections_found}/4 sections, but not all had valid label and value pairs.")
            
            if all_sections_valid and sections_found == 4:
                print("✅ TEST PASSED: All 4 dashboard sections found with valid labels and values!")
            else:
                print("❌ TEST FAILED: One or more dashboard sections are missing or have invalid data!")
                
        except Exception as e:
            print(f"❌ TEST FAILED: Unexpected error in dashboard sections test - {str(e)}")
            print(f"Current URL: {self.driver.current_url}")
            
            # Take a screenshot for debugging
            try:
                self.driver.save_screenshot("dashboard_error_screenshot.png")
                print("📸 Screenshot saved as 'dashboard_error_screenshot.png'")
            except:
                pass
                
            self.fail(f"Dashboard sections test failed: {str(e)}")

def run_login_tests():
    """Function to run the login tests in the correct order"""
    # Create test suite with specific order
    suite = unittest.TestSuite()
    
    # Run invalid login first (this doesn't affect session)
    suite.addTest(VentureIntelligenceLoginTest('test_invalid_login'))
    
    # Then run successful login to establish session
    suite.addTest(VentureIntelligenceLoginTest('test_successful_login'))
    
    # Finally test dashboard sections (using established session)
    suite.addTest(VentureIntelligenceLoginTest('test_dashboard_sections'))
    
    # Run the comprehensive All Time Figures test
    suite.addTest(VentureIntelligenceLoginTest('test_all_time_figures_sections'))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result

if __name__ == "__main__":
    print("=" * 60)
    print("VENTURE INTELLIGENCE LOGIN TEST SUITE")
    print("=" * 60)
    
    # Run the tests
    test_result = run_login_tests()
    
    # Print summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    print(f"Tests run: {test_result.testsRun}")
    print(f"Failures: {len(test_result.failures)}")
    print(f"Errors: {len(test_result.errors)}")
    
    if test_result.wasSuccessful():
        print("🎉 ALL TESTS PASSED!")
    else:
        print("❌ SOME TESTS FAILED!")
        for failure in test_result.failures:
            print(f"FAILURE: {failure[0]} - {failure[1]}")
        for error in test_result.errors:
            print(f"ERROR: {error[0]} - {error[1]}")