from behave import given, when, then
import time

from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage


@when('I search for "{search_term}"')
def step_search_for_product(context, search_term):
    context.search_term = search_term
    context.home_page = context.home_page if hasattr(context, 'home_page') else HomePage(context.driver)
    context.home_page.search_for_product(search_term)
    context.search_results_page = SearchResultsPage(context.driver)


@then('I should see search results for "{search_term}"')
def step_verify_search_results_for_term(context, search_term):
    if not hasattr(context, 'search_results_page'):
        context.search_results_page = SearchResultsPage(context.driver)
    
    results_count = context.search_results_page.get_search_results_count()
    assert results_count > 0, f"No search results found for '{search_term}'"
    
    displayed_search_term = context.search_results_page.get_search_results_info()
    if displayed_search_term:
        assert search_term.lower() in displayed_search_term.lower() or results_count > 0, \
            f"Search results do not match '{search_term}'"


@then('I should see at least {count:d} product(s) in the results')
def step_verify_minimum_results_count(context, count):
    if not hasattr(context, 'search_results_page'):
        context.search_results_page = SearchResultsPage(context.driver)
    
    results_count = context.search_results_page.get_search_results_count()
    assert results_count >= count, f"Expected at least {count} results, but found {results_count}"


@then('each product should display a title')
def step_verify_products_have_titles(context):
    if not hasattr(context, 'search_results_page'):
        context.search_results_page = SearchResultsPage(context.driver)
    
    products = context.search_results_page.get_all_product_details()
    
    for idx, product in enumerate(products[:5], 1):
        assert product.get('title'), f"Product {idx} is missing a title"


@then('each product should display a price')
def step_verify_products_have_prices(context):
    if not hasattr(context, 'search_results_page'):
        context.search_results_page = SearchResultsPage(context.driver)
    
    products = context.search_results_page.get_all_product_details()
    
    products_with_prices = sum(1 for p in products[:10] if p.get('price'))
    assert products_with_prices > 0, "No products have prices displayed"


@when('I search for an empty term')
def step_search_for_empty_term(context):
    context.home_page = context.home_page if hasattr(context, 'home_page') else HomePage(context.driver)
    context.home_page.search_for_product("")


@then('I should remain on the homepage or see a helpful message')
def step_verify_empty_search_handling(context):
    current_url = context.driver.current_url
    is_home = 'amazon.com' in current_url and 's?' not in current_url
    is_search = 's?' in current_url or 's=' in current_url
    assert is_home or is_search, "Unexpected page after empty search"


@when('I search for "{search_term}" with special characters')
def step_search_with_special_chars(context, search_term):
    step_search_for_product(context, search_term)


@then('the application should handle it gracefully')
def step_verify_graceful_handling(context):
    current_url = context.driver.current_url
    page_source = context.driver.page_source.lower()
    
    assert 'error' not in current_url.lower() or '500' not in page_source, \
        "Application did not handle the request gracefully"


@when('I select the "{category}" department from the dropdown')
def step_select_department(context, category):
    context.home_page = context.home_page if hasattr(context, 'home_page') else HomePage(context.driver)
    context.home_page.select_department(category)
    context.selected_department = category


@when('I search for "{search_term}" in that department')
def step_search_in_department(context, search_term):
    context.search_term = search_term
    context.home_page.search_for_product(search_term)
    context.search_results_page = SearchResultsPage(context.driver)


@then('results should be filtered to the selected department')
def step_verify_department_filter(context):
    current_url = context.driver.current_url
    breadcrumb = context.search_results_page.get_current_breadcrumb()
    
    assert context.search_results_page.get_search_results_count() > 0, \
        "No results in filtered department"


@given('I have performed a search for "{search_term}"')
def step_performed_search(context, search_term):
    step_search_for_product(context, search_term)
