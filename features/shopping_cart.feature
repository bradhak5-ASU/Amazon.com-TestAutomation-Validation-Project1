@cart
Feature: Shopping Cart
  As a customer
  I want to manage items in my shopping cart
  So that I can purchase the products I want

  Background:
    Given I am on the Amazon home page

  @smoke @cart_add
  Scenario: Add a product to cart from search results
    When I search for "USB cable"
    And I click on the first product
    And I add the product to cart
    Then the cart count should be updated to 1
    And I should see an add to cart confirmation

  @cart_verify
  Scenario: Verify cart contents after adding item
    When I search for "notebook"
    And I click on the first product
    And I add the product to cart
    And I navigate to the cart
    Then I should see the product in the cart
    And the cart should not be empty

  @cart_update_quantity
  Scenario: Update item quantity in cart
    Given I have added a product to the cart
    When I navigate to the cart
    And I update the quantity of the first item to 2
    Then the item quantity should be 2
    And the cart subtotal should be updated

  @cart_remove
  Scenario: Remove item from cart
    Given I have added a product to the cart
    When I navigate to the cart
    And I remove the first item from the cart
    Then the cart should be empty

  @cart_multiple
  Scenario: Add multiple different products to cart
    When I search for "phone case"
    And I click on the first product
    And I add the product to cart
    And I click on the Amazon logo
    And I search for "screen protector"
    And I click on the first product
    And I add the product to cart
    Then the cart count should be updated to 2

  @cart_persist
  Scenario: Cart persists after navigation
    When I search for "mouse pad"
    And I click on the first product
    And I add the product to cart
    And I click on the Amazon logo
    And I navigate to the cart
    Then the cart should not be empty
    And I should see the product in the cart

  @cart_empty
  Scenario: Verify empty cart message
    When I navigate to the cart
    And I remove all items from the cart if any
    Then I should see the empty cart message
