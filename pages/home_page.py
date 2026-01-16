from typing import List
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage


class HomePage(BasePage):
    SEARCH_INPUT = (By.ID, "twotabsearchtextbox")
    SEARCH_BUTTON = (By.ID, "nav-search-submit-button")
    SEARCH_DROPDOWN = (By.ID, "searchDropdownBox")
    SEARCH_SUGGESTIONS = (By.CSS_SELECTOR, "div.s-suggestion")
    
    AMAZON_LOGO = (By.ID, "nav-logo-sprites")
    CART_ICON = (By.ID, "nav-cart")
    CART_COUNT = (By.ID, "nav-cart-count")
    SIGN_IN_LINK = (By.ID, "nav-link-accountList")
    SIGN_IN_TEXT = (By.CSS_SELECTOR, "#nav-link-accountList .nav-line-1")
    
    HAMBURGER_MENU = (By.ID, "nav-hamburger-menu")
    ALL_MENU_BUTTON = (By.CSS_SELECTOR, "a[data-csa-c-slot-id='nav_cs_0']")
    NAV_MAIN = (By.ID, "nav-main")
    DEPARTMENT_LINKS = (By.CSS_SELECTOR, "#nav-xshop a")
    
    MENU_ITEMS = (By.CSS_SELECTOR, "ul.hmenu-visible li a")
    MAIN_MENU = (By.ID, "hmenu-content")
    
    FOOTER = (By.ID, "navFooter")
    BACK_TO_TOP = (By.ID, "navBackToTop")
    
    TODAYS_DEALS = (By.CSS_SELECTOR, "a[data-csa-c-slot-id='nav_cs_1']")
    
    LOCATION_LINK = (By.ID, "nav-global-location-popover-link")
    LANGUAGE_SELECTOR = (By.ID, "icp-nav-flyout")

    def __init__(self, driver: WebDriver):
        super().__init__(driver)
        self.url = self.config.get_base_url()

    def open(self) -> 'HomePage':
        self.navigate_to(self.url)
        self.wait_for_page_load()
        self.logger.info("Opened Amazon home page")
        return self

    def click_logo_to_go_home(self) -> 'HomePage':
        self.click(self.AMAZON_LOGO)
        self.wait_for_page_load()
        return self

    def search_for_product(self, search_term: str) -> None:
        self.enter_text(self.SEARCH_INPUT, search_term)
        self.click(self.SEARCH_BUTTON)
        self.wait_for_page_load()
        self.logger.info(f"Searched for: {search_term}")

    def enter_search_text(self, search_term: str) -> None:
        self.enter_text(self.SEARCH_INPUT, search_term)

    def click_search_button(self) -> None:
        self.click(self.SEARCH_BUTTON)
        self.wait_for_page_load()

    def get_search_text(self) -> str:
        return self.get_attribute(self.SEARCH_INPUT, "value")

    def clear_search_box(self) -> None:
        search_input = self.wait_for_element(self.SEARCH_INPUT, condition='clickable')
        search_input.clear()

    def select_search_category(self, category: str) -> None:
        self.select_from_dropdown(self.SEARCH_DROPDOWN, category, by='visible_text')

    def get_search_suggestions(self) -> List[str]:
        return self.get_all_texts(self.SEARCH_SUGGESTIONS)

    def is_search_bar_visible(self) -> bool:
        return self.is_element_visible(self.SEARCH_INPUT)

    def is_cart_icon_visible(self) -> bool:
        return self.is_element_visible(self.CART_ICON)

    def is_sign_in_link_visible(self) -> bool:
        return self.is_element_visible(self.SIGN_IN_LINK)

    def is_amazon_logo_visible(self) -> bool:
        return self.is_element_visible(self.AMAZON_LOGO)

    def is_on_home_page(self) -> bool:
        current_url = self.get_current_url()
        return 'amazon.com' in current_url and '/s?' not in current_url

    def get_cart_count(self) -> int:
        try:
            count_text = self.get_text(self.CART_COUNT)
            return int(count_text) if count_text.isdigit() else 0
        except Exception:
            return 0

    def click_cart(self) -> None:
        self.click(self.CART_ICON)
        self.wait_for_page_load()
        self.logger.info("Clicked cart icon")

    def get_sign_in_text(self) -> str:
        return self.get_text(self.SIGN_IN_TEXT)

    def click_sign_in(self) -> None:
        self.click(self.SIGN_IN_LINK)
        self.wait_for_page_load()

    def open_hamburger_menu(self) -> None:
        self.click(self.HAMBURGER_MENU)
        self.wait_for_element(self.MAIN_MENU, timeout=5)

    def get_department_links(self) -> List[str]:
        return self.get_all_texts(self.DEPARTMENT_LINKS)

    def click_department(self, department_name: str) -> None:
        department_locator = (By.XPATH, f"//a[contains(@class, 'nav-a') and contains(text(), '{department_name}')]")
        self.click(department_locator)
        self.wait_for_page_load()

    def click_todays_deals(self) -> None:
        self.click(self.TODAYS_DEALS)
        self.wait_for_page_load()

    def click_location_selector(self) -> None:
        self.click(self.LOCATION_LINK)

    def get_delivery_location(self) -> str:
        return self.get_text(self.LOCATION_LINK)

    def verify_key_elements_present(self) -> dict:
        elements = {
            'search_bar': self.is_search_bar_visible(),
            'search_button': self.is_element_visible(self.SEARCH_BUTTON),
            'cart_icon': self.is_cart_icon_visible(),
            'sign_in_link': self.is_sign_in_link_visible(),
            'amazon_logo': self.is_amazon_logo_visible(),
            'hamburger_menu': self.is_element_visible(self.HAMBURGER_MENU),
        }
        self.logger.info(f"Key elements verification: {elements}")
        return elements

    def get_page_title(self) -> str:
        return self.driver.title
