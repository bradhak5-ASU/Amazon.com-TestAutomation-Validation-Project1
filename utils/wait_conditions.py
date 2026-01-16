from typing import Tuple
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement


class element_has_stopped_moving:
    def __init__(self, locator: Tuple[str, str]):
        self.locator = locator
        self.previous_location = None

    def __call__(self, driver: WebDriver) -> bool:
        try:
            element = driver.find_element(*self.locator)
            current_location = element.location
            
            if self.previous_location is None:
                self.previous_location = current_location
                return False
            
            if current_location == self.previous_location:
                return True
            
            self.previous_location = current_location
            return False
        except Exception:
            return False


class element_attribute_contains:
    def __init__(self, locator: Tuple[str, str], attribute: str, value: str):
        self.locator = locator
        self.attribute = attribute
        self.value = value

    def __call__(self, driver: WebDriver) -> bool:
        try:
            element = driver.find_element(*self.locator)
            attr_value = element.get_attribute(self.attribute)
            return attr_value is not None and self.value in attr_value
        except Exception:
            return False


class text_matches_pattern:
    def __init__(self, locator: Tuple[str, str], pattern: str):
        self.locator = locator
        self.pattern = pattern

    def __call__(self, driver: WebDriver) -> WebElement:
        import re
        try:
            element = driver.find_element(*self.locator)
            if re.search(self.pattern, element.text):
                return element
            return False
        except Exception:
            return False


class page_url_contains:
    def __init__(self, url_substring: str):
        self.url_substring = url_substring

    def __call__(self, driver: WebDriver) -> bool:
        return self.url_substring in driver.current_url


class cart_count_updated:
    def __init__(self, previous_count: int):
        self.previous_count = previous_count

    def __call__(self, driver: WebDriver) -> bool:
        try:
            from selenium.webdriver.common.by import By
            count_element = driver.find_element(By.ID, "nav-cart-count")
            current_count = int(count_element.text)
            return current_count != self.previous_count
        except Exception:
            return False


class element_text_changed:
    def __init__(self, locator: Tuple[str, str], original_text: str):
        self.locator = locator
        self.original_text = original_text

    def __call__(self, driver: WebDriver) -> bool:
        try:
            element = driver.find_element(*self.locator)
            return element.text != self.original_text
        except Exception:
            return False
