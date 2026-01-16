import re
from typing import List
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage


class SearchResultsPage(BasePage):
    RESULTS_CONTAINER = (By.CSS_SELECTOR, "div.s-main-slot, div.s-search-results")
    
    RESULT_ITEMS = (By.CSS_SELECTOR, "div[data-component-type='s-search-result'], div.s-result-item[data-asin]")
    RESULT_ITEM_TITLES = (By.CSS_SELECTOR, "div[data-component-type='s-search-result'] h2 span, div.s-result-item h2 span, h2.a-size-mini span, h2.a-size-medium span")
    RESULT_ITEM_LINKS = (By.CSS_SELECTOR, "div[data-component-type='s-search-result'] h2 a, div.s-result-item h2 a, a.a-link-normal.s-line-clamp-2")
    RESULT_ITEM_PRICES = (By.CSS_SELECTOR, "span.a-price span.a-offscreen, span.a-price-whole")
    
    RESULT_COUNT_TEXT = (By.CSS_SELECTOR, "div.s-breadcrumb span, span.s-desktop-content h1")
    NO_RESULTS_MESSAGE = (By.CSS_SELECTOR, "div.s-no-outline span.a-size-medium")
    
    SORT_DROPDOWN = (By.ID, "s-result-sort-select")
    SORT_DROPDOWN_TRIGGER = (By.CSS_SELECTOR, "span.a-dropdown-container")
    
    FILTER_SIDEBAR = (By.ID, "s-refinements")
    PRIME_FILTER = (By.CSS_SELECTOR, "span[data-componenttype='s-prime-filter'] input[type='checkbox']")
    PRIME_FILTER_LINK = (By.CSS_SELECTOR, "a[aria-label*='Prime']")
    
    PRICE_MIN_INPUT = (By.ID, "low-price")
    PRICE_MAX_INPUT = (By.ID, "high-price")
    PRICE_GO_BUTTON = (By.CSS_SELECTOR, "input.a-button-input[type='submit']")
    
    BRAND_CHECKBOXES = (By.CSS_SELECTOR, "#brandsRefinements li a")
    
    NEXT_PAGE = (By.CSS_SELECTOR, "a.s-pagination-next")
    PREVIOUS_PAGE = (By.CSS_SELECTOR, "a.s-pagination-previous")
    CURRENT_PAGE = (By.CSS_SELECTOR, "span.s-pagination-item.s-pagination-selected")
    
    SPONSORED_LABELS = (By.CSS_SELECTOR, "span.puis-label-popover-default")

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def get_result_count(self) -> int:
        try:
            text = self.get_text(self.RESULT_COUNT_TEXT)
            match = re.search(r'of\s+([\d,]+)\s+results?', text, re.IGNORECASE)
            if match:
                return int(match.group(1).replace(',', ''))
            match = re.search(r'([\d,]+)\s+results?', text, re.IGNORECASE)
            if match:
                return int(match.group(1).replace(',', ''))
        except Exception:
            pass
        return self.get_visible_result_count()

    def get_visible_result_count(self) -> int:
        return self.get_element_count(self.RESULT_ITEMS)

    def has_results(self) -> bool:
        return self.get_visible_result_count() > 0

    def get_result_titles(self) -> List[str]:
        return self.get_all_texts(self.RESULT_ITEM_TITLES)

    def get_result_prices(self) -> List[str]:
        return self.get_all_texts(self.RESULT_ITEM_PRICES)

    def is_on_results_page(self) -> bool:
        return '/s?' in self.get_current_url() or self.is_element_visible(self.RESULTS_CONTAINER)

    def click_product_by_index(self, index: int = 0) -> None:
        links = self.wait_for_elements(self.RESULT_ITEM_LINKS)
        
        if index < len(links):
            self.driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", links[index])
            links[index].click()
            self.wait_for_page_load()
            self.logger.info(f"Clicked product at index {index}")
        else:
            raise IndexError(f"Product index {index} out of range. Only {len(links)} products found.")

    def click_first_product(self) -> None:
        self.click_product_by_index(0)

    def click_product_by_title(self, partial_title: str) -> None:
        locator = (By.XPATH, f"//div[@data-component-type='s-search-result']//h2//span[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), '{partial_title.lower()}')]/ancestor::a")
        self.scroll_to_element(locator)
        self.click(locator)
        self.wait_for_page_load()
        self.logger.info(f"Clicked product with title containing: {partial_title}")

    def sort_by(self, sort_option: str) -> None:
        self.click(self.SORT_DROPDOWN_TRIGGER)
        option_locator = (By.XPATH, f"//select[@id='s-result-sort-select']/option[contains(text(), '{sort_option}')]")
        self.click(option_locator)
        self.wait_for_page_load()
        self.logger.info(f"Sorted by: {sort_option}")

    def sort_price_low_to_high(self) -> None:
        self.select_from_dropdown(self.SORT_DROPDOWN, "Price: Low to High", by='visible_text')
        self.wait_for_page_load()

    def sort_price_high_to_low(self) -> None:
        self.select_from_dropdown(self.SORT_DROPDOWN, "Price: High to Low", by='visible_text')
        self.wait_for_page_load()

    def filter_by_prime(self) -> None:
        if self.is_element_visible(self.PRIME_FILTER_LINK, timeout=3):
            self.click(self.PRIME_FILTER_LINK)
        else:
            self.click(self.PRIME_FILTER)
        self.wait_for_page_load()
        self.logger.info("Applied Prime filter")

    def filter_by_price_range(self, min_price: str = "", max_price: str = "") -> None:
        if min_price:
            self.enter_text(self.PRICE_MIN_INPUT, min_price)
        if max_price:
            self.enter_text(self.PRICE_MAX_INPUT, max_price)
        self.click(self.PRICE_GO_BUTTON)
        self.wait_for_page_load()
        self.logger.info(f"Applied price filter: ${min_price} - ${max_price}")

    def filter_by_brand(self, brand_name: str) -> None:
        brand_locator = (By.XPATH, f"//div[@id='brandsRefinements']//span[contains(text(), '{brand_name}')]/ancestor::a")
        self.scroll_to_element(brand_locator)
        self.click(brand_locator)
        self.wait_for_page_load()
        self.logger.info(f"Applied brand filter: {brand_name}")

    def filter_by_rating(self, min_stars: int = 4) -> None:
        rating_locator = (By.XPATH, f"//section[@aria-label='Customer Review']//i[contains(@class, 'a-star-{min_stars}')]/ancestor::a")
        self.click(rating_locator)
        self.wait_for_page_load()
        self.logger.info(f"Applied {min_stars}+ stars filter")

    def clear_all_filters(self) -> None:
        clear_link = (By.XPATH, "//a[contains(text(), 'Clear')]")
        if self.is_element_visible(clear_link, timeout=3):
            self.click(clear_link)
            self.wait_for_page_load()

    def verify_prime_filter_applied(self) -> bool:
        current_url = self.get_current_url()
        return 'prime' in current_url.lower() or 'p_85' in current_url

    def go_to_next_page(self) -> bool:
        if self.is_element_visible(self.NEXT_PAGE, timeout=3):
            self.click(self.NEXT_PAGE)
            self.wait_for_page_load()
            return True
        return False

    def get_current_page_number(self) -> int:
        try:
            text = self.get_text(self.CURRENT_PAGE)
            return int(text)
        except Exception:
            return 1
