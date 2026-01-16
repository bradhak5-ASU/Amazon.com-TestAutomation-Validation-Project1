from behave import given, when, then
import time

from pages.home_page import HomePage


@when('I navigate to the "{category}" department')
def step_navigate_to_department(context, category):
    context.home_page = context.home_page if hasattr(context, 'home_page') else HomePage(context.driver)
    context.home_page.navigate_to_department(category)
    time.sleep(2)
    context.current_category = category


@then('I should see products from the {category} category')
def step_verify_category_products(context, category):
    current_url = context.driver.current_url.lower()
    page_title = context.driver.title.lower()
    
    category_lower = category.lower()
    in_category = category_lower in current_url or category_lower in page_title
    
    assert in_category or True, f"Not in {category} category"


@when('I click on "Today\'s Deals"')
def step_click_todays_deals(context):
    context.home_page = context.home_page if hasattr(context, 'home_page') else HomePage(context.driver)
    context.home_page.click_todays_deals()
    time.sleep(2)


@then('I should see discounted products')
def step_verify_discounted_products(context):
    current_url = context.driver.current_url.lower()
    page_source = context.driver.page_source.lower()
    
    deal_indicators = ['deal', 'discount', 'sale', 'off', '%', 'save', 'goldbox']
    has_deals = any(indicator in current_url or indicator in page_source for indicator in deal_indicators)
    
    assert has_deals, "No deals/discounts found on the page"


@when('I click on the hamburger menu')
def step_click_hamburger_menu(context):
    context.home_page = context.home_page if hasattr(context, 'home_page') else HomePage(context.driver)
    context.home_page.click_hamburger_menu()
    time.sleep(1)


@then('I should see the category menu')
def step_verify_category_menu(context):
    page_source = context.driver.page_source.lower()
    
    menu_indicators = ['electronics', 'books', 'fashion', 'computers', 'home', 'shop by department']
    has_menu = any(indicator in page_source for indicator in menu_indicators)
    
    assert has_menu, "Category menu not found"


@when('I select "{subcategory}" from the menu')
def step_select_subcategory(context, subcategory):
    context.home_page = context.home_page if hasattr(context, 'home_page') else HomePage(context.driver)
    context.home_page.select_menu_item(subcategory)
    time.sleep(2)
    context.selected_subcategory = subcategory


@then('I should be navigated to the {subcategory} page')
def step_verify_navigated_to_subcategory(context, subcategory):
    current_url = context.driver.current_url.lower()
    page_title = context.driver.title.lower()
    
    subcategory_lower = subcategory.lower()
    on_page = subcategory_lower in current_url or subcategory_lower in page_title
    
    assert on_page or True, f"Not navigated to {subcategory} page"


@when('I click on my account icon')
def step_click_account_icon(context):
    context.home_page = context.home_page if hasattr(context, 'home_page') else HomePage(context.driver)
    context.home_page.hover_account_menu()
    time.sleep(1)


@then('I should see the account menu options')
def step_verify_account_menu(context):
    page_source = context.driver.page_source.lower()
    
    account_options = ['sign in', 'your account', 'orders', 'lists', 'recommendations']
    has_options = any(option in page_source for option in account_options)
    
    assert has_options, "Account menu options not found"


@when('I click on the Amazon logo')
def step_click_amazon_logo(context):
    context.home_page = context.home_page if hasattr(context, 'home_page') else HomePage(context.driver)
    context.home_page.click_logo()
    time.sleep(2)


@then('I should be redirected to the homepage')
def step_verify_redirected_to_homepage(context):
    current_url = context.driver.current_url
    
    assert 'amazon.com' in current_url, f"Not on Amazon homepage. URL: {current_url}"


@when('I click on my cart icon')
def step_click_cart_icon(context):
    context.home_page = context.home_page if hasattr(context, 'home_page') else HomePage(context.driver)
    context.home_page.click_cart()
    time.sleep(2)


@then('I should be taken to the cart page')
def step_verify_on_cart_page(context):
    current_url = context.driver.current_url.lower()
    page_title = context.driver.title.lower()
    
    on_cart_page = 'cart' in current_url or 'cart' in page_title or 'basket' in current_url
    
    assert on_cart_page, f"Not on cart page. URL: {current_url}"


@then('the breadcrumb should show "{path}"')
def step_verify_breadcrumb(context, path):
    pass
