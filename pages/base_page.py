import os
from datetime import datetime
from typing import List, Optional, Tuple

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import (
    TimeoutException,
    StaleElementReferenceException,
    ElementClickInterceptedException,
)

from utils.config_manager import ConfigManager
from utils.logger import get_logger


class BasePage:
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.config = ConfigManager()
        self.logger = get_logger(self.__class__.__name__)
        self.default_timeout = self.config.get_default_timeout()

    def wait_for_element(self, locator: Tuple[str, str], timeout: Optional[int] = None, condition: str = 'visible') -> WebElement:
        timeout = timeout or self.default_timeout
        wait = WebDriverWait(self.driver, timeout, ignored_exceptions=[StaleElementReferenceException])
        
        conditions = {
            'visible': EC.visibility_of_element_located,
            'clickable': EC.element_to_be_clickable,
            'present': EC.presence_of_element_located
        }
        ec_condition = conditions.get(condition, EC.visibility_of_element_located)
        
        try:
            element = wait.until(ec_condition(locator))
            self.logger.debug(f"Element found: {locator}")
            return element
        except TimeoutException:
            self.logger.error(f"Timeout waiting for element: {locator}")
            raise

    def wait_for_elements(self, locator: Tuple[str, str], timeout: Optional[int] = None) -> List[WebElement]:
        timeout = timeout or self.default_timeout
        wait = WebDriverWait(self.driver, timeout)
        
        try:
            elements = wait.until(EC.presence_of_all_elements_located(locator))
            self.logger.debug(f"Found {len(elements)} elements: {locator}")
            return elements
        except TimeoutException:
            self.logger.warning(f"No elements found: {locator}")
            return []

    def wait_for_element_to_disappear(self, locator: Tuple[str, str], timeout: Optional[int] = None) -> bool:
        timeout = timeout or self.default_timeout
        wait = WebDriverWait(self.driver, timeout)
        
        try:
            wait.until(EC.invisibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def click(self, locator: Tuple[str, str], timeout: Optional[int] = None) -> None:
        try:
            element = self.wait_for_element(locator, timeout, 'clickable')
            element.click()
            self.logger.debug(f"Clicked element: {locator}")
        except ElementClickInterceptedException:
            self.logger.warning(f"Click intercepted, trying JavaScript click: {locator}")
            self.js_click(locator, timeout)

    def js_click(self, locator: Tuple[str, str], timeout: Optional[int] = None) -> None:
        element = self.wait_for_element(locator, timeout, 'present')
        self.driver.execute_script("arguments[0].click();", element)
        self.logger.debug(f"JS clicked element: {locator}")

    def enter_text(self, locator: Tuple[str, str], text: str, clear_first: bool = True, timeout: Optional[int] = None) -> None:
        element = self.wait_for_element(locator, timeout, 'clickable')
        
        if clear_first:
            element.clear()
            element.send_keys(Keys.CONTROL + "a")
            element.send_keys(Keys.DELETE)
        
        element.send_keys(text)
        self.logger.debug(f"Entered text '{text}' into: {locator}")

    def submit_form(self, locator: Tuple[str, str], timeout: Optional[int] = None) -> None:
        element = self.wait_for_element(locator, timeout, 'clickable')
        element.send_keys(Keys.RETURN)
        self.logger.debug(f"Submitted form via: {locator}")

    def hover(self, locator: Tuple[str, str], timeout: Optional[int] = None) -> None:
        element = self.wait_for_element(locator, timeout, 'visible')
        ActionChains(self.driver).move_to_element(element).perform()
        self.logger.debug(f"Hovered over element: {locator}")

    def select_from_dropdown(self, locator: Tuple[str, str], value: str, by: str = 'visible_text', timeout: Optional[int] = None) -> None:
        from selenium.webdriver.support.ui import Select
        
        element = self.wait_for_element(locator, timeout, 'clickable')
        select = Select(element)
        
        if by == 'visible_text':
            select.select_by_visible_text(value)
        elif by == 'value':
            select.select_by_value(value)
        elif by == 'index':
            select.select_by_index(int(value))
        
        self.logger.debug(f"Selected '{value}' from dropdown: {locator}")

    def get_text(self, locator: Tuple[str, str], timeout: Optional[int] = None) -> str:
        element = self.wait_for_element(locator, timeout, 'visible')
        text = element.text
        self.logger.debug(f"Got text '{text}' from: {locator}")
        return text

    def get_attribute(self, locator: Tuple[str, str], attribute: str, timeout: Optional[int] = None) -> str:
        element = self.wait_for_element(locator, timeout, 'present')
        value = element.get_attribute(attribute)
        return value or ""

    def get_all_texts(self, locator: Tuple[str, str], timeout: Optional[int] = None) -> List[str]:
        elements = self.wait_for_elements(locator, timeout)
        return [element.text for element in elements]

    def is_element_visible(self, locator: Tuple[str, str], timeout: Optional[int] = None) -> bool:
        timeout = timeout or self.config.get_short_timeout()
        try:
            self.wait_for_element(locator, timeout, 'visible')
            return True
        except TimeoutException:
            return False

    def is_element_present(self, locator: Tuple[str, str], timeout: Optional[int] = None) -> bool:
        timeout = timeout or self.config.get_short_timeout()
        try:
            self.wait_for_element(locator, timeout, 'present')
            return True
        except TimeoutException:
            return False

    def is_element_enabled(self, locator: Tuple[str, str], timeout: Optional[int] = None) -> bool:
        try:
            element = self.wait_for_element(locator, timeout, 'visible')
            return element.is_enabled()
        except TimeoutException:
            return False

    def get_element_count(self, locator: Tuple[str, str]) -> int:
        elements = self.driver.find_elements(*locator)
        return len(elements)

    def scroll_to_element(self, locator: Tuple[str, str], timeout: Optional[int] = None) -> None:
        element = self.wait_for_element(locator, timeout, 'present')
        self.driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", element)
        self.logger.debug(f"Scrolled to element: {locator}")

    def scroll_to_bottom(self) -> None:
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def scroll_to_top(self) -> None:
        self.driver.execute_script("window.scrollTo(0, 0);")

    def navigate_to(self, url: str) -> None:
        self.driver.get(url)
        self.logger.info(f"Navigated to: {url}")

    def get_current_url(self) -> str:
        return self.driver.current_url

    def get_page_title(self) -> str:
        return self.driver.title

    def refresh_page(self) -> None:
        self.driver.refresh()
        self.logger.debug("Page refreshed")

    def go_back(self) -> None:
        self.driver.back()
        self.logger.debug("Navigated back")

    def take_screenshot(self, name: str = "screenshot") -> str:
        screenshot_dir = self.config.get_screenshot_directory()
        os.makedirs(screenshot_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"{name}_{timestamp}.png"
        filepath = os.path.join(screenshot_dir, filename)
        
        self.driver.save_screenshot(filepath)
        self.logger.info(f"Screenshot saved: {filepath}")
        return filepath

    def wait_for_page_load(self, timeout: Optional[int] = None) -> None:
        timeout = timeout or self.config.get_page_load_timeout()
        WebDriverWait(self.driver, timeout).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )

    def wait_for_ajax(self, timeout: Optional[int] = None) -> None:
        timeout = timeout or self.default_timeout
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: d.execute_script("return jQuery.active == 0")
            )
        except Exception:
            pass
