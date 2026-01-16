@search
Feature: Product Search
  As a customer
  I want to search for products on Amazon
  So that I can find items I want to purchase

  Background:
    Given I am on the Amazon home page

  @smoke @search_basic
  Scenario: Search for a product by keyword
    When I search for "wireless headphones"
    Then I should see search results displayed
    And the result count should be greater than zero
    And the search results should contain relevant products

  @search_multiple
  Scenario Outline: Search for different product categories
    When I search for "<search_term>"
    Then I should see search results displayed
    And the result count should be greater than zero

    Examples:
      | search_term             |
      | laptop                  |
      | python programming book |
      | kitchen utensils        |
      | running shoes           |

  @search_empty
  Scenario: Search with no results
    When I search for "xyznonexistentproduct12345"
    Then I should see no results or a suggestions message

  @search_partial
  Scenario: Search with partial keyword
    When I search for "iph"
    Then I should see search results displayed
    And the results should include products related to "iphone"

  @search_special
  Scenario: Search with special characters
    When I search for "USB-C cable"
    Then I should see search results displayed
    And the result count should be greater than zero

  @search_suggestions
  Scenario: Verify search suggestions appear
    When I type "laptop" in the search box without submitting
    Then I should see search suggestions appear
