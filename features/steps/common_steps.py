from behave import given, when, then
import time

from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage


@given('I am on the Amazon homepage')
def step_open_amazon_homepage(context):
    context.home_page = HomePage(context.driver)
    context.home_page.navigate_to_home()
    context.home_page.wait_for_page_to_load()


@given('I am on the Amazon home page')
def step_open_amazon_home_page(context):
    step_open_amazon_homepage(context)


@then('I should see the Amazon logo')
def step_verify_amazon_logo(context):
    assert context.home_page.is_logo_displayed(), "Amazon logo is not displayed"


@then('the page title should contain "{text}"')
def step_verify_page_title(context, text):
    title = context.driver.title
    assert text.lower() in title.lower(), f"Page title '{title}' does not contain '{text}'"


@then('I should see the search bar')
def step_verify_search_bar(context):
    assert context.home_page.is_search_box_displayed(), "Search bar is not displayed"


@when('I wait for {seconds:d} seconds')
def step_wait_for_seconds(context, seconds):
    time.sleep(seconds)


@then('the current URL should contain "{text}"')
def step_verify_url_contains(context, text):
    current_url = context.driver.current_url
    assert text.lower() in current_url.lower(), f"URL '{current_url}' does not contain '{text}'"


@then('I should see search results')
def step_verify_search_results_displayed(context):
    if not hasattr(context, 'search_results_page'):
        context.search_results_page = SearchResultsPage(context.driver)
    
    results_count = context.search_results_page.get_search_results_count()
    assert results_count > 0, "No search results are displayed"
