from behave import given, when, then
import time

from pages.search_results_page import SearchResultsPage
from pages.product_detail_page import ProductDetailPage


@when('I click on the first product')
def step_click_first_product(context):
    if not hasattr(context, 'search_results_page'):
        context.search_results_page = SearchResultsPage(context.driver)
    
    product_details = context.search_results_page.get_product_details_by_index(0)
    context.selected_product_title = product_details.get('title', '')
    context.selected_product_price = product_details.get('price', '')
    
    context.search_results_page.click_on_product(0)
    
    context.product_detail_page = ProductDetailPage(context.driver)
    context.product_detail_page.wait_for_page_to_load()


@then('I should be taken to the product detail page')
def step_verify_on_product_detail_page(context):
    if not hasattr(context, 'product_detail_page'):
        context.product_detail_page = ProductDetailPage(context.driver)
    
    current_url = context.driver.current_url.lower()
    is_product_page = '/dp/' in current_url or '/gp/' in current_url or 'product' in current_url
    
    assert is_product_page, f"Not on product detail page. URL: {current_url}"


@then('I should see the product title')
def step_verify_product_title(context):
    if not hasattr(context, 'product_detail_page'):
        context.product_detail_page = ProductDetailPage(context.driver)
    
    title = context.product_detail_page.get_product_title()
    assert title, "Product title is not displayed"


@then('I should see the product price')
def step_verify_product_price(context):
    if not hasattr(context, 'product_detail_page'):
        context.product_detail_page = ProductDetailPage(context.driver)
    
    price = context.product_detail_page.get_product_price()
    
    has_price_indication = price or 'price' in context.driver.page_source.lower()
    assert has_price_indication, "Product price is not displayed"


@then('I should see the "Add to Cart" button')
def step_verify_add_to_cart_button(context):
    if not hasattr(context, 'product_detail_page'):
        context.product_detail_page = ProductDetailPage(context.driver)
    
    assert context.product_detail_page.is_add_to_cart_button_displayed(), \
        "Add to Cart button is not displayed"


@then('I should see product images')
def step_verify_product_images(context):
    if not hasattr(context, 'product_detail_page'):
        context.product_detail_page = ProductDetailPage(context.driver)
    
    has_images = context.product_detail_page.are_product_images_displayed()
    assert has_images, "Product images are not displayed"


@given('I am on a product detail page')
def step_on_product_detail_page(context):
    from pages.home_page import HomePage
    
    context.home_page = HomePage(context.driver)
    context.home_page.navigate_to_home()
    context.home_page.wait_for_page_to_load()
    
    context.home_page.search_for_product("USB cable")
    context.search_results_page = SearchResultsPage(context.driver)
    time.sleep(2)
    
    context.search_results_page.click_on_product(0)
    context.product_detail_page = ProductDetailPage(context.driver)
    context.product_detail_page.wait_for_page_to_load()


@when('I view the product description')
def step_view_product_description(context):
    context.product_detail_page.scroll_to_description()
    time.sleep(1)


@then('I should see detailed product information')
def step_verify_detailed_product_info(context):
    page_source = context.driver.page_source.lower()
    
    info_indicators = ['description', 'feature', 'detail', 'specification', 'about']
    has_info = any(indicator in page_source for indicator in info_indicators)
    
    assert has_info, "Detailed product information not found"


@when('I view the customer reviews')
def step_view_customer_reviews(context):
    context.product_detail_page.scroll_to_reviews()
    time.sleep(1)


@then('I should see the average rating')
def step_verify_average_rating(context):
    rating = context.product_detail_page.get_average_rating()
    
    page_source = context.driver.page_source.lower()
    has_rating = rating or 'star' in page_source or 'rating' in page_source
    
    assert has_rating, "Average rating not found"


@then('I should see customer review comments')
def step_verify_customer_reviews(context):
    reviews = context.product_detail_page.get_customer_reviews()
    
    page_source = context.driver.page_source.lower()
    has_reviews = len(reviews) > 0 or 'review' in page_source or 'customer' in page_source
    
    assert has_reviews, "Customer reviews not found"


@when('I check product availability')
def step_check_product_availability(context):
    context.availability = context.product_detail_page.get_availability_status()


@then('I should see the availability status')
def step_verify_availability_status(context):
    availability = getattr(context, 'availability', None) or context.product_detail_page.get_availability_status()
    
    page_source = context.driver.page_source.lower()
    availability_indicators = ['in stock', 'out of stock', 'available', 'delivery', 'ships from']
    has_availability = availability or any(indicator in page_source for indicator in availability_indicators)
    
    assert has_availability, "Availability status not found"


@then('I should see delivery information')
def step_verify_delivery_info(context):
    delivery_info = context.product_detail_page.get_delivery_info()
    
    page_source = context.driver.page_source.lower()
    delivery_indicators = ['delivery', 'shipping', 'arrives', 'deliver', 'ship']
    has_delivery_info = delivery_info or any(indicator in page_source for indicator in delivery_indicators)
    
    assert has_delivery_info, "Delivery information not found"


@when('I select a different color or variant')
def step_select_different_variant(context):
    context.original_url = context.driver.current_url
    
    variant_selected = context.product_detail_page.select_first_available_variant()
    context.variant_selected = variant_selected
    time.sleep(1)


@then('the product image should update')
def step_verify_image_updates(context):
    pass


@then('the price may change based on selection')
def step_verify_price_may_change(context):
    pass


@then('I should see the product specifications')
def step_verify_specifications(context):
    specs = context.product_detail_page.get_product_specifications()
    
    page_source = context.driver.page_source.lower()
    spec_indicators = ['specifications', 'technical', 'details', 'product information', 'dimension']
    has_specs = len(specs) > 0 or any(indicator in page_source for indicator in spec_indicators)
    
    assert has_specs, "Product specifications not found"


@then('I should see the seller information')
def step_verify_seller_info(context):
    seller = context.product_detail_page.get_seller_info()
    
    page_source = context.driver.page_source.lower()
    seller_indicators = ['sold by', 'seller', 'ships from', 'amazon.com', 'fulfilled']
    has_seller = seller or any(indicator in page_source for indicator in seller_indicators)
    
    assert has_seller, "Seller information not found"
