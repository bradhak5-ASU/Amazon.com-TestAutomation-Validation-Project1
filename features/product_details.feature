@product
Feature: Product Details
  As a customer
  I want to view product details
  So that I can make informed purchase decisions

  Background:
    Given I am on the Amazon home page

  @smoke @product_details
  Scenario: Verify product detail page elements
    When I search for "bluetooth speaker"
    And I click on the first product
    Then I should be on the product detail page
    And I should see the product title
    And I should see the product price
    And I should see the product rating
    And I should see the Add to Cart button

  @product_image
  Scenario: Verify product image is displayed
    When I search for "headphones"
    And I click on the first product
    Then I should see the product image displayed

  @product_description
  Scenario: Verify product description is available
    When I search for "laptop stand"
    And I click on the first product
    Then I should see product feature bullets or description

  @product_rating_details
  Scenario: View product rating details
    When I search for "wireless mouse"
    And I click on the first product
    Then I should see the product rating
    And I should see the number of customer reviews

  @product_availability
  Scenario: Check product availability status
    When I search for "popular book"
    And I click on the first product
    Then I should see the availability status

  @product_price_formats
  Scenario: Verify price display format
    When I search for "kitchen knife"
    And I click on the first product
    Then the product price should be in valid format

  @product_quantity
  Scenario: Select product quantity before adding to cart
    When I search for "pen set"
    And I click on the first product
    And I set the quantity to 2
    And I add the product to cart
    Then the cart count should reflect the quantity added

  @product_multiple_view
  Scenario: View multiple products from search results
    When I search for "water bottle"
    And I click on product at index 0
    Then I should see the product title
    When I navigate back
    And I click on product at index 1
    Then I should see the product title
