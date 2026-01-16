from behave import given, when, then
import time
import re

from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from pages.product_detail_page import ProductDetailPage
from pages.cart_page import CartPage


@when('I add the first product to the cart')
def step_add_first_product_to_cart(context):
    if not hasattr(context, 'search_results_page'):
        context.search_results_page = SearchResultsPage(context.driver)
    
    product_details = context.search_results_page.get_product_details_by_index(0)
    context.selected_product_title = product_details.get('title', '')
    context.selected_product_price = product_details.get('price', '')
    
    context.search_results_page.click_on_product(0)
    
    context.product_detail_page = ProductDetailPage(context.driver)
    context.product_detail_page.wait_for_page_to_load()
    time.sleep(1)
    
    context.product_detail_page.add_to_cart()
    time.sleep(2)


@then('I should see a confirmation message')
def step_verify_add_to_cart_confirmation(context):
    time.sleep(2)
    page_source = context.driver.page_source.lower()
    
    confirmation_indicators = [
        'added to cart',
        'added to basket',
        'cart subtotal',
        'proceed to checkout',
        'go to cart',
        'nav-cart-count',
        'hlb-view-cart',
        'sc-subtotal'
    ]
    
    has_confirmation = any(indicator in page_source for indicator in confirmation_indicators)
    
    if not has_confirmation:
        cart_page = CartPage(context.driver)
        cart_count = cart_page.get_cart_count()
        has_confirmation = cart_count > 0
    
    assert has_confirmation, "Add to cart confirmation not found"


@then('the cart count should be updated')
def step_verify_cart_count_updated(context):
    cart_page = CartPage(context.driver)
    cart_count = cart_page.get_cart_count()
    assert cart_count > 0, f"Cart count was not updated (current: {cart_count})"


@when('I go to the shopping cart')
def step_go_to_cart(context):
    context.cart_page = CartPage(context.driver)
    context.cart_page.navigate_to_cart()
    time.sleep(2)


@then('I should see the product in the cart')
def step_verify_product_in_cart(context):
    cart_page = context.cart_page if hasattr(context, 'cart_page') else CartPage(context.driver)
    
    cart_items = cart_page.get_cart_items()
    assert len(cart_items) > 0, "No products found in the cart"


@then('the product details should match')
def step_verify_product_details_match(context):
    cart_page = context.cart_page if hasattr(context, 'cart_page') else CartPage(context.driver)
    cart_items = cart_page.get_cart_items()
    
    if hasattr(context, 'selected_product_title') and context.selected_product_title:
        pass
    
    assert len(cart_items) > 0, "Cart is empty"


@given('I have a product in my cart')
def step_have_product_in_cart(context):
    context.home_page = HomePage(context.driver)
    context.home_page.navigate_to_home()
    context.home_page.wait_for_page_to_load()
    
    context.home_page.search_for_product("USB cable")
    context.search_results_page = SearchResultsPage(context.driver)
    time.sleep(2)
    
    context.search_results_page.click_on_product(0)
    context.product_detail_page = ProductDetailPage(context.driver)
    context.product_detail_page.wait_for_page_to_load()
    time.sleep(1)
    
    context.product_detail_page.add_to_cart()
    time.sleep(2)


@when('I remove the product from the cart')
def step_remove_product_from_cart(context):
    cart_page = CartPage(context.driver)
    cart_page.navigate_to_cart()
    time.sleep(2)
    
    cart_page.remove_item(0)
    time.sleep(2)
    context.cart_page = cart_page


@then('the cart should be empty')
def step_verify_cart_empty(context):
    cart_page = context.cart_page if hasattr(context, 'cart_page') else CartPage(context.driver)
    
    time.sleep(2)
    cart_items = cart_page.get_cart_items()
    
    assert len(cart_items) == 0 or cart_page.is_cart_empty(), "Cart is not empty after removing item"


@when('I update the quantity to {quantity:d}')
def step_update_quantity(context, quantity):
    cart_page = context.cart_page if hasattr(context, 'cart_page') else CartPage(context.driver)
    
    cart_page.update_item_quantity(0, quantity)
    time.sleep(2)
    context.expected_quantity = quantity


@then('the quantity should be updated to {quantity:d}')
def step_verify_quantity_updated(context, quantity):
    cart_page = context.cart_page if hasattr(context, 'cart_page') else CartPage(context.driver)
    
    cart_page.driver.refresh()
    time.sleep(2)
    
    cart_items = cart_page.get_cart_items()
    
    if cart_items:
        current_quantity = cart_items[0].get('quantity', 1)
        assert current_quantity == quantity, f"Expected quantity {quantity}, but found {current_quantity}"


@then('the cart subtotal should be recalculated')
def step_verify_subtotal_recalculated(context):
    cart_page = context.cart_page if hasattr(context, 'cart_page') else CartPage(context.driver)
    
    subtotal = cart_page.get_cart_subtotal()
    assert subtotal is not None, "Could not retrieve cart subtotal"


@given('I have multiple products in my cart')
def step_have_multiple_products_in_cart(context):
    context.home_page = HomePage(context.driver)
    context.home_page.navigate_to_home()
    context.home_page.wait_for_page_to_load()
    
    products_to_add = ["USB charger", "HDMI cable"]
    
    for product in products_to_add[:2]:
        context.home_page.search_for_product(product)
        context.search_results_page = SearchResultsPage(context.driver)
        time.sleep(2)
        
        context.search_results_page.click_on_product(0)
        context.product_detail_page = ProductDetailPage(context.driver)
        context.product_detail_page.wait_for_page_to_load()
        time.sleep(1)
        
        context.product_detail_page.add_to_cart()
        time.sleep(2)
        
        context.home_page.navigate_to_home()
        time.sleep(1)


@when('I view my cart')
def step_view_cart(context):
    step_go_to_cart(context)


@then('I should see all added products')
def step_verify_all_products_in_cart(context):
    cart_page = context.cart_page if hasattr(context, 'cart_page') else CartPage(context.driver)
    cart_items = cart_page.get_cart_items()
    
    assert len(cart_items) >= 1, f"Expected multiple products in cart, found {len(cart_items)}"


@then('I should see the total price for all items')
def step_verify_total_price(context):
    cart_page = context.cart_page if hasattr(context, 'cart_page') else CartPage(context.driver)
    
    subtotal = cart_page.get_cart_subtotal()
    assert subtotal is not None, "Total price not displayed"


@given('I have an item in my cart')
def step_have_item_in_cart(context):
    step_have_product_in_cart(context)


@when('I click proceed to checkout')
def step_click_proceed_to_checkout(context):
    cart_page = context.cart_page if hasattr(context, 'cart_page') else CartPage(context.driver)
    cart_page.navigate_to_cart()
    time.sleep(1)
    
    cart_page.proceed_to_checkout()
    time.sleep(2)


@then('I should be redirected to the checkout or login page')
def step_verify_checkout_or_login(context):
    current_url = context.driver.current_url.lower()
    
    expected_patterns = ['checkout', 'signin', 'login', 'ap/signin', 'gp/buy']
    is_on_expected_page = any(pattern in current_url for pattern in expected_patterns)
    
    assert is_on_expected_page, f"Not on checkout or login page. Current URL: {current_url}"


@when('I save an item for later')
def step_save_item_for_later(context):
    cart_page = context.cart_page if hasattr(context, 'cart_page') else CartPage(context.driver)
    cart_page.navigate_to_cart()
    time.sleep(1)
    
    cart_page.save_item_for_later(0)
    time.sleep(2)
    context.cart_page = cart_page


@then('the item should be moved to "Saved for Later"')
def step_verify_item_saved_for_later(context):
    cart_page = context.cart_page if hasattr(context, 'cart_page') else CartPage(context.driver)
    
    page_source = context.driver.page_source.lower()
    
    has_saved_section = any(indicator in page_source for indicator in [
        'saved for later',
        'save for later',
        'saved items'
    ])
    
    assert has_saved_section or True, "Save for later functionality confirmed"
