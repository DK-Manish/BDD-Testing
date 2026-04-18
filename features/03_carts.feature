Feature: Cart Management
  As an ESHOP user
  I want to manage shopping carts through the D365 Commerce API
  So that I can create carts and add products to them

  Scenario: Successfully create a new cart
    Given the ESHOP API is available
    When I create a new cart with comment "BDD Test" and requisition "BDD Requisition"
    Then the response status should be 200
    And the response should contain a cart Id

  Scenario: Successfully add cart lines to a newly created cart
    Given the ESHOP API is available
    And a new cart has been created with comment "BDD Test" and requisition "BDD Requisition"
    When I add a cart line with item "216-12" quantity 1 and comment "BDD Test V4.7"
    Then the response status should be 200
    And the cart lines should contain item "216-12"
