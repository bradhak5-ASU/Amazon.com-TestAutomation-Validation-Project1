import os
from typing import Optional
from selenium import webdriver

from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.remote.webdriver import WebDriver
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager

from utils.config_manager import ConfigManager


class DriverFactory:
    _supported_browsers = ['chrome', 'firefox', 'edge']

    @classmethod
    def create_driver(cls, browser_name: Optional[str] = None) -> WebDriver:
        config = ConfigManager()
        browser = (browser_name or config.get_browser_name()).lower()
        
        if browser not in cls._supported_browsers:
            raise ValueError(f"Unsupported browser: '{browser}'. Supported browsers: {cls._supported_browsers}")
        
        if browser == 'chrome':
            driver = cls._create_chrome_driver(config)
        elif browser == 'firefox':
            driver = cls._create_firefox_driver(config)
        elif browser == 'edge':
            driver = cls._create_edge_driver(config)
        
        cls._configure_driver(driver, config)
        return driver

    @classmethod
    def _create_chrome_driver(cls, config: ConfigManager) -> WebDriver:
        options = ChromeOptions()
        
        if config.is_headless():
            options.add_argument('--headless=new')
        
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')
        options.add_argument('--disable-extensions')
        options.add_argument('--disable-infobars')
        options.add_argument('--disable-notifications')
        options.add_argument('--disable-popup-blocking')
        
        options.add_experimental_option('excludeSwitches', ['enable-automation'])
        options.add_experimental_option('useAutomationExtension', False)
        
        options.add_argument(
            '--user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) '
            'AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        )
        
        try:
            driver_path = ChromeDriverManager().install()
            
            # Fix for ARM Macs where webdriver-manager may return wrong file
            if 'THIRD_PARTY_NOTICES' in driver_path or not os.access(driver_path, os.X_OK):
                driver_dir = os.path.dirname(driver_path)
                for f in os.listdir(driver_dir):
                    if f == 'chromedriver' or f == 'chromedriver.exe':
                        driver_path = os.path.join(driver_dir, f)
                        break
            
            service = ChromeService(executable_path=driver_path)
            return webdriver.Chrome(service=service, options=options)
        except Exception as e:
            raise RuntimeError(f"Failed to create Chrome driver: {e}")

    @classmethod
    def _create_firefox_driver(cls, config: ConfigManager) -> WebDriver:
        options = FirefoxOptions()
        
        if config.is_headless():
            options.add_argument('--headless')
        
        options.set_preference('dom.webnotifications.enabled', False)
        options.set_preference('geo.enabled', False)
        
        try:
            service = FirefoxService(GeckoDriverManager().install())
            return webdriver.Firefox(service=service, options=options)
        except Exception as e:
            raise RuntimeError(f"Failed to create Firefox driver: {e}")

    @classmethod
    def _create_edge_driver(cls, config: ConfigManager) -> WebDriver:
        options = EdgeOptions()
        
        if config.is_headless():
            options.add_argument('--headless')
        
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        
        try:
            service = EdgeService(EdgeChromiumDriverManager().install())
            return webdriver.Edge(service=service, options=options)
        except Exception as e:
            raise RuntimeError(f"Failed to create Edge driver: {e}")

    @classmethod
    def _configure_driver(cls, driver: WebDriver, config: ConfigManager) -> None:
        window_size = config.get_window_size()
        
        if window_size == 'maximize':
            driver.maximize_window()
        elif 'x' in window_size:
            width, height = map(int, window_size.split('x'))
            driver.set_window_size(width, height)
        
        page_load_timeout = config.get_page_load_timeout()
        driver.set_page_load_timeout(page_load_timeout)
        
        implicit_wait = config.get('timeouts.implicit', 0)
        driver.implicitly_wait(implicit_wait)

    @classmethod
    def quit_driver(cls, driver: WebDriver) -> None:
        if driver:
            try:
                driver.quit()
            except Exception:
                pass
