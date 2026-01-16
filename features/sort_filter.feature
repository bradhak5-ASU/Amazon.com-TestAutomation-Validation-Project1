@sort @filter
Feature: Sort and Filter
  As a customer
  I want to sort and filter search results
  So that I can find products that match my preferences

  Background:
    Given I am on the Amazon home page

  @smoke @sort_price_low
  Scenario: Sort results by price low to high
    When I search for "laptop bag"
    And I sort results by "Price: Low to High"
    Then the results should be sorted by price in ascending order

  @sort_price_high
  Scenario: Sort results by price high to low
    When I search for "gaming keyboard"
    And I sort results by "Price: High to Low"
    Then the results should be sorted by price in descending order

  @sort_reviews
  Scenario: Sort results by customer reviews
    When I search for "wireless earbuds"
    And I sort results by "Avg. Customer Review"
    Then the results should display highly rated products first

  @filter_prime
  Scenario: Filter results by Prime eligibility
    When I search for "coffee maker"
    And I apply the Prime filter
    Then the results should show Prime eligible items
    And the Prime filter should be active in the URL

  @filter_price_range
  Scenario: Filter results by price range
    When I search for "backpack"
    And I set the minimum price to "25"
    And I set the maximum price to "75"
    And I apply the price filter
    Then the results should show products within the price range

  @filter_brand
  Scenario: Filter results by brand
    When I search for "running shoes"
    And I filter by brand "Nike"
    Then the results should show products from the selected brand

  @filter_rating
  Scenario: Filter results by customer rating
    When I search for "yoga mat"
    And I filter by 4 stars and up
    Then the results should show products with 4+ star ratings

  @filter_combined
  Scenario: Apply multiple filters
    When I search for "headphones"
    And I apply the Prime filter
    And I sort results by "Price: Low to High"
    Then the results should show Prime eligible items
    And the results should be sorted by price in ascending order

  @filter_clear
  Scenario: Clear applied filters
    When I search for "monitor"
    And I apply the Prime filter
    And I clear all filters
    Then all filters should be removed
    And I should see more results than before

  @sort_persist
  Scenario: Sort preference persists during pagination
    When I search for "books"
    And I sort results by "Price: Low to High"
    And I go to the next page
    Then the results should still be sorted by price in ascending order
