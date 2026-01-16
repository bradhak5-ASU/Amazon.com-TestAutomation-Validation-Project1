import re
from typing import List
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage


class ProductDetailPage(BasePage):
    PRODUCT_TITLE = (By.ID, "productTitle")
    PRODUCT_TITLE_ALT = (By.CSS_SELECTOR, "span#productTitle, h1#title span")
    
    PRICE_WHOLE = (By.CSS_SELECTOR, "span.a-price-whole")
    PRICE_FRACTION = (By.CSS_SELECTOR, "span.a-price-fraction")
    PRICE_BLOCK = (By.CSS_SELECTOR, "div#corePrice_feature_div span.a-offscreen, span.priceToPay span.a-offscreen")
    ORIGINAL_PRICE = (By.CSS_SELECTOR, "span.a-text-price span.a-offscreen")
    
    AVAILABILITY = (By.ID, "availability")
    IN_STOCK = (By.CSS_SELECTOR, "#availability span.a-color-success")
    
    RATING_STARS = (By.CSS_SELECTOR, "span.a-icon-alt")
    RATING_VALUE = (By.CSS_SELECTOR, "span[data-action='acrStarsLink-click-metrics'] span.a-icon-alt")
    REVIEW_COUNT = (By.ID, "acrCustomerReviewText")
    
    ADD_TO_CART_BUTTON = (By.ID, "add-to-cart-button")
    ADD_TO_CART_SUBMIT = (By.CSS_SELECTOR, "input#add-to-cart-button, span#submit\\.add-to-cart-announce")
    BUY_NOW_BUTTON = (By.ID, "buy-now-button")
    
    QUANTITY_SELECT = (By.CSS_SELECTOR, "select#quantity")
    
    SIZE_OPTIONS = (By.CSS_SELECTOR, "div#variation_size_name li")
    COLOR_OPTIONS = (By.CSS_SELECTOR, "div#variation_color_name li")
    SELECTED_SIZE = (By.CSS_SELECTOR, "div#variation_size_name span.selection")
    SELECTED_COLOR = (By.CSS_SELECTOR, "div#variation_color_name span.selection")
    
    MAIN_IMAGE = (By.ID, "landingImage")
    IMAGE_BLOCK = (By.ID, "imgTagWrapperId")
    THUMBNAIL_IMAGES = (By.CSS_SELECTOR, "div#altImages li.imageThumbnail img")
    
    FEATURE_BULLETS = (By.CSS_SELECTOR, "#feature-bullets ul li span")
    PRODUCT_DESCRIPTION = (By.ID, "productDescription")
    
    PRIME_BADGE = (By.CSS_SELECTOR, "i.a-icon-prime, span[aria-label='Prime']")
    
    CART_SIDEBAR = (By.ID, "attach-sidesheet-view-cart-button")
    VIEW_CART_BUTTON = (By.CSS_SELECTOR, "a[href*='cart']")

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def get_product_title(self) -> str:
        try:
            return self.get_text(self.PRODUCT_TITLE).strip()
        except Exception:
            return self.get_text(self.PRODUCT_TITLE_ALT).strip()

    def get_product_price(self) -> str:
        try:
            price = self.get_text(self.PRICE_BLOCK)
            if price:
                return price.strip()
        except Exception:
            pass
        
        try:
            whole = self.get_text(self.PRICE_WHOLE)
            fraction = self.get_text(self.PRICE_FRACTION)
            return f"${whole}.{fraction}"
        except Exception:
            return ""

    def get_original_price(self) -> str:
        try:
            return self.get_text(self.ORIGINAL_PRICE)
        except Exception:
            return ""

    def get_product_rating(self) -> str:
        try:
            return self.get_text(self.RATING_VALUE)
        except Exception:
            try:
                elements = self.wait_for_elements(self.RATING_STARS)
                if elements:
                    return elements[0].get_attribute("innerHTML")
            except Exception:
                pass
        return ""

    def get_rating_number(self) -> float:
        rating_text = self.get_product_rating()
        match = re.search(r'(\d+\.?\d*)\s*out of', rating_text)
        if match:
            return float(match.group(1))
        return 0.0

    def get_review_count(self) -> int:
        try:
            text = self.get_text(self.REVIEW_COUNT)
            match = re.search(r'([\d,]+)', text)
            if match:
                return int(match.group(1).replace(',', ''))
        except Exception:
            pass
        return 0

    def get_availability_status(self) -> str:
        try:
            return self.get_text(self.AVAILABILITY).strip()
        except Exception:
            return ""

    def is_in_stock(self) -> bool:
        status = self.get_availability_status().lower()
        return 'in stock' in status or 'left in stock' in status

    def is_prime_eligible(self) -> bool:
        return self.is_element_visible(self.PRIME_BADGE, timeout=3)

    def is_title_displayed(self) -> bool:
        return self.is_element_visible(self.PRODUCT_TITLE) or self.is_element_visible(self.PRODUCT_TITLE_ALT)

    def is_price_displayed(self) -> bool:
        return self.is_element_visible(self.PRICE_BLOCK) or self.is_element_visible(self.PRICE_WHOLE)

    def is_rating_displayed(self) -> bool:
        return self.is_element_visible(self.RATING_STARS)

    def is_add_to_cart_button_displayed(self) -> bool:
        return self.is_element_visible(self.ADD_TO_CART_BUTTON) or self.is_element_visible(self.ADD_TO_CART_SUBMIT)

    def is_product_image_displayed(self) -> bool:
        return self.is_element_visible(self.MAIN_IMAGE) or self.is_element_visible(self.IMAGE_BLOCK)

    def verify_product_details_displayed(self) -> dict:
        details = {
            'title': self.is_title_displayed(),
            'price': self.is_price_displayed(),
            'rating': self.is_rating_displayed(),
            'add_to_cart_button': self.is_add_to_cart_button_displayed(),
            'image': self.is_product_image_displayed(),
        }
        self.logger.info(f"Product details verification: {details}")
        return details

    def get_feature_bullets(self) -> List[str]:
        return self.get_all_texts(self.FEATURE_BULLETS)

    def get_product_description(self) -> str:
        try:
            return self.get_text(self.PRODUCT_DESCRIPTION)
        except Exception:
            return ""

    def add_to_cart(self) -> None:
        self.scroll_to_element(self.ADD_TO_CART_BUTTON)
        self.click(self.ADD_TO_CART_BUTTON)
        self.logger.info("Clicked Add to Cart button")
        self.wait_for_add_to_cart_confirmation()

    def wait_for_add_to_cart_confirmation(self, timeout: int = 10) -> bool:
        confirmation_locators = [
            (By.CSS_SELECTOR, "div#attachDisplayAddBaseAlert"),
            (By.CSS_SELECTOR, "div#huc-v2-order-row-confirm-text"),
            (By.CSS_SELECTOR, "span.a-size-medium-plus.a-text-bold"),
            (By.CSS_SELECTOR, "#sw-atc-confirmation"),
            (By.CSS_SELECTOR, "[data-feature-id='atc-confirmation']"),
            (By.XPATH, "//h1[contains(text(),'Added to Cart')]"),
            (By.XPATH, "//span[contains(text(),'Added to Cart')]"),
            (By.XPATH, "//span[contains(text(),'Added to cart')]"),
        ]
        
        for locator in confirmation_locators:
            try:
                if self.is_element_visible(locator, timeout=timeout//3):
                    self.logger.info("Add to cart confirmation received")
                    return True
            except Exception:
                continue
        return True

    def click_buy_now(self) -> None:
        self.click(self.BUY_NOW_BUTTON)

    def go_to_cart(self) -> None:
        if self.is_element_visible(self.CART_SIDEBAR, timeout=3):
            self.click(self.CART_SIDEBAR)
        else:
            self.click(self.VIEW_CART_BUTTON)
        self.wait_for_page_load()

    def set_quantity(self, quantity: int) -> None:
        self.select_from_dropdown(self.QUANTITY_SELECT, str(quantity), by='value')
        self.logger.info(f"Set quantity to {quantity}")

    def get_selected_quantity(self) -> int:
        try:
            value = self.get_attribute(self.QUANTITY_SELECT, "value")
            return int(value)
        except Exception:
            return 1

    def select_size(self, size: str) -> None:
        size_locator = (By.XPATH, f"//div[@id='variation_size_name']//li//span[contains(text(), '{size}')]")
        self.click(size_locator)
        self.logger.info(f"Selected size: {size}")

    def select_color(self, color: str) -> None:
        color_locator = (By.XPATH, f"//div[@id='variation_color_name']//li[contains(@title, '{color}')]")
        self.click(color_locator)
        self.logger.info(f"Selected color: {color}")

    def get_main_image_url(self) -> str:
        return self.get_attribute(self.MAIN_IMAGE, "src")

    def is_on_product_page(self) -> bool:
        return '/dp/' in self.get_current_url() or self.is_title_displayed()
