import re
import time
from typing import List, Dict
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class CartPage(BasePage):
    CART_CONTAINER = (By.ID, "sc-active-cart")
    CART_FORM = (By.CSS_SELECTOR, "form#activeCartViewForm")
    
    CART_ITEMS = (By.CSS_SELECTOR, "div[data-name='Active Items'] div.sc-list-item")
    CART_ITEM_NAMES = (By.CSS_SELECTOR, "div.sc-list-item span.a-truncate-cut")
    CART_ITEM_TITLES = (By.CSS_SELECTOR, "div.sc-list-item .sc-product-title a")
    CART_ITEM_PRICES = (By.CSS_SELECTOR, "div.sc-list-item span.sc-product-price")
    CART_ITEM_ROWS = (By.CSS_SELECTOR, "div[data-asin]")
    
    ITEM_QUANTITY_DROPDOWN = (By.CSS_SELECTOR, "select.a-native-dropdown[name*='quantity']")
    ITEM_DELETE_BUTTON = (By.CSS_SELECTOR, "input[data-action='delete']")
    
    CART_COUNT = (By.ID, "nav-cart-count")
    CART_SUBTOTAL = (By.CSS_SELECTOR, "span#sc-subtotal-amount-activecart span.sc-price")
    CART_SUBTOTAL_ALT = (By.CSS_SELECTOR, "#sc-subtotal-amount-buybox span.a-price-whole")
    
    EMPTY_CART_MESSAGE = (By.CSS_SELECTOR, "div.sc-your-amazon-cart-is-empty h2")
    CART_EMPTY_HEADING = (By.XPATH, "//h2[contains(text(), 'Your Amazon Cart is empty')]")
    
    PROCEED_TO_CHECKOUT = (By.CSS_SELECTOR, "input[name='proceedToRetailCheckout']")
    CHECKOUT_BUTTON = (By.ID, "sc-buy-box-ptc-button")

    def __init__(self, driver: WebDriver):
        super().__init__(driver)
        self.cart_url = f"{self.config.get_base_url()}/cart"

    def open(self) -> 'CartPage':
        self.navigate_to(self.cart_url)
        self.wait_for_page_load()
        self.logger.info("Opened cart page")
        return self

    def is_on_cart_page(self) -> bool:
        return '/cart' in self.get_current_url() or self.is_element_visible(self.CART_CONTAINER)

    def is_cart_empty(self) -> bool:
        return self.is_element_visible(self.EMPTY_CART_MESSAGE, timeout=3) or \
               self.is_element_visible(self.CART_EMPTY_HEADING, timeout=3) or \
               self.get_cart_item_count() == 0

    def get_cart_item_count(self) -> int:
        items = self.driver.find_elements(*self.CART_ITEM_ROWS)
        return len(items)

    def get_cart_count_from_header(self) -> int:
        try:
            count_text = self.get_text(self.CART_COUNT)
            return int(count_text) if count_text.isdigit() else 0
        except Exception:
            return 0

    def get_cart_subtotal(self) -> str:
        try:
            return self.get_text(self.CART_SUBTOTAL)
        except Exception:
            try:
                return self.get_text(self.CART_SUBTOTAL_ALT)
            except Exception:
                return ""

    def get_subtotal_as_float(self) -> float:
        subtotal_text = self.get_cart_subtotal()
        match = re.search(r'[\d,]+\.?\d*', subtotal_text.replace(',', ''))
        if match:
            return float(match.group())
        return 0.0

    def get_item_names(self) -> List[str]:
        try:
            return self.get_all_texts(self.CART_ITEM_TITLES)
        except Exception:
            return self.get_all_texts(self.CART_ITEM_NAMES)

    def get_item_prices(self) -> List[str]:
        return self.get_all_texts(self.CART_ITEM_PRICES)

    def get_all_cart_items(self) -> List[Dict]:
        items = []
        item_rows = self.wait_for_elements(self.CART_ITEM_ROWS)
        
        for row in item_rows:
            try:
                item = {
                    'name': row.find_element(By.CSS_SELECTOR, ".sc-product-title").text,
                    'price': row.find_element(By.CSS_SELECTOR, ".sc-product-price").text,
                    'asin': row.get_attribute("data-asin"),
                }
                items.append(item)
            except Exception:
                continue
        return items

    def is_item_in_cart(self, product_name: str) -> bool:
        item_names = self.get_item_names()
        return any(product_name.lower() in name.lower() for name in item_names)

    def update_item_quantity(self, item_index: int, new_quantity: int) -> None:
        quantity_dropdowns = self.wait_for_elements(self.ITEM_QUANTITY_DROPDOWN)
        
        if item_index < len(quantity_dropdowns):
            dropdown = quantity_dropdowns[item_index]
            self.driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", dropdown)
            
            from selenium.webdriver.support.ui import Select
            select = Select(dropdown)
            
            if new_quantity == 0:
                select.select_by_value("0")
            else:
                select.select_by_value(str(new_quantity))
            
            self.wait_for_cart_update()
            self.logger.info(f"Updated item {item_index} quantity to {new_quantity}")
        else:
            raise IndexError(f"Item index {item_index} out of range")

    def update_first_item_quantity(self, new_quantity: int) -> None:
        self.update_item_quantity(0, new_quantity)

    def get_item_quantity(self, item_index: int) -> int:
        quantity_dropdowns = self.wait_for_elements(self.ITEM_QUANTITY_DROPDOWN)
        
        if item_index < len(quantity_dropdowns):
            from selenium.webdriver.support.ui import Select
            select = Select(quantity_dropdowns[item_index])
            return int(select.first_selected_option.get_attribute("value"))
        return 0

    def wait_for_cart_update(self, timeout: int = 10) -> None:
        WebDriverWait(self.driver, timeout).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )
        time.sleep(1)

    def remove_item(self, item_index: int) -> None:
        item_rows = self.wait_for_elements(self.CART_ITEM_ROWS)
        
        if item_index < len(item_rows):
            delete_button = item_rows[item_index].find_element(
                By.CSS_SELECTOR, "input[data-action='delete'], span.a-color-link[data-action='delete']"
            )
            delete_button.click()
            self.wait_for_cart_update()
            self.logger.info(f"Removed item at index {item_index}")
        else:
            raise IndexError(f"Item index {item_index} out of range")

    def remove_first_item(self) -> None:
        self.remove_item(0)

    def remove_all_items(self) -> None:
        while not self.is_cart_empty():
            try:
                self.remove_first_item()
            except Exception:
                break
        self.logger.info("Removed all items from cart")

    def proceed_to_checkout(self) -> None:
        if self.is_element_visible(self.CHECKOUT_BUTTON, timeout=3):
            self.click(self.CHECKOUT_BUTTON)
        else:
            self.click(self.PROCEED_TO_CHECKOUT)
        self.wait_for_page_load()
        self.logger.info("Proceeded to checkout")

    def is_checkout_button_visible(self) -> bool:
        return self.is_element_visible(self.CHECKOUT_BUTTON) or self.is_element_visible(self.PROCEED_TO_CHECKOUT)

    def verify_cart_updated(self, expected_count: int) -> bool:
        actual_count = self.get_cart_item_count()
        return actual_count == expected_count

    def verify_item_quantity(self, item_index: int, expected_quantity: int) -> bool:
        actual_quantity = self.get_item_quantity(item_index)
        return actual_quantity == expected_quantity
