# from selenium.webdriver import Chrome
import time

from pageObjects.LoginPage import LoginPage
from utilities.customLogger import create_logger

logger = create_logger(filename='Logs/logs.log', filemode='a')

class Test001Login:

    def test_verify_login_page_title(self, setup):
        logger.info("************ Test001Login ************")
        logger.info("************ test_verify_login_page_title STARTED ************")
        driver = setup
        driver.get(url='https://practicetestautomation.com/practice-test-login/')
        time.sleep(2)
        expected_title = "Test Login | Practice Test Automation"
        if driver.title == expected_title:
            # driver.quit()
            logger.info("************ test_verify_login_page_title PASSED ************")
            assert True
        else:
            driver.save_screenshot(filename="Screenshots/test_verify_login_page_title.png")
            logger.error("************ test_verify_login_page_title FAILED ************")
            # driver.quit()
            assert False

    def test_login_positive(self, setup):
        logger.info("************ test_login_positive STARTED ************")
        driver = setup
        driver.get(url='https://practicetestautomation.com/practice-test-login/')
        time.sleep(2)

        lp = LoginPage(driver=driver)
        lp.set_username(username='student')
        time.sleep(2)
        lp.set_password(password='Password123')
        time.sleep(2)
        lp.login()
        time.sleep(2)

        new_page_url = driver.current_url
        expected_string_url = "practicetestautomation.com/logged-in-successfully/"
        if expected_string_url in new_page_url:
            lp.logout()
            time.sleep(2)
            logger.info("************ test_login_positive PASSED ************")
            # driver.quit()
            assert True
        else:
            time.sleep(2)
            driver.save_screenshot(filename="Screenshots/test_login_positive.png")
            logger.error("************ test_login_positive FAILED ************")
            # driver.quit()
            assert False

    def test_negative_username(self, setup):
            logger.info("************ test_negative_username STARTED ************")
            driver = setup
            driver.get(url='https://practicetestautomation.com/practice-test-login/')
            time.sleep(2)

            lp = LoginPage(driver=driver)
            lp.set_username(username="incorrectUser")
            time.sleep(2)
            lp.set_password(password="Password123")
            time.sleep(2)
            lp.login()
            time.sleep(2)

            if "Your username is invalid!" in driver.page_source:
                logger.info("************ test_negative_username PASSED ************")
                # driver.quit()
                assert True
            else:
                driver.save_screenshot(filename="Screenshots/test_negative_username.png")
                logger.error("************ test_negative_username FAILED ************")
                # driver.quit()
                assert False