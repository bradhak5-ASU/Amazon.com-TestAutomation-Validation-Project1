"""
Page Objects Package

This package contains all Page Object Model classes for the Amazon test automation framework.

Available Page Objects:
- BasePage: Foundation class with common methods
- HomePage: Amazon home page interactions
- SearchResultsPage: Search results page interactions
- ProductDetailPage: Product detail page interactions
- CartPage: Shopping cart page interactions
"""

from pages.base_page import BasePage
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from pages.product_detail_page import ProductDetailPage
from pages.cart_page import CartPage

__all__ = [
    'BasePage',
    'HomePage',
    'SearchResultsPage',
    'ProductDetailPage',
    'CartPage',
]
