@navigation
Feature: Site Navigation
  As a customer
  I want to navigate through Amazon's website
  So that I can browse different sections and find what I need

  Background:
    Given I am on the Amazon home page

  @smoke @nav_home
  Scenario: Verify home page key elements are present
    Then I should see the search bar
    And I should see the cart icon
    And I should see the sign-in link
    And I should see the Amazon logo

  @nav_logo
  Scenario: Navigate to home page via logo
    When I search for "laptop"
    And I click on the Amazon logo
    Then I should be on the home page

  @nav_cart
  Scenario: Navigate to cart from home page
    When I click on the cart icon
    Then I should be on the cart page

  @nav_departments
  Scenario: Navigate through department categories
    When I open the hamburger menu
    Then I should see department categories listed

  @nav_deals
  Scenario: Navigate to Today's Deals
    When I click on Today's Deals link
    Then I should be on the deals page

  @nav_search_category
  Scenario: Search within a specific category
    When I select "Electronics" from the search category dropdown
    And I search for "cable"
    Then I should see search results displayed
    And the results should be filtered to Electronics category

  @nav_back
  Scenario: Browser back navigation works correctly
    When I search for "laptop"
    And I click on the first product
    And I navigate back
    Then I should see search results displayed
