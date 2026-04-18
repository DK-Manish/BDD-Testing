Feature: Product APIs
  As an ESHOP user
  I want to search and retrieve product information from D365 Commerce
  So that I can browse products, check pricing and availability

  Scenario: Search products by search condition using basic search
    Given the ESHOP API is available
    When I search products with basic search using condition "216-12"
    Then the response status should be 200
    And the product search results should not be empty
    And the first product should have "ItemId" equal to "216-12"

  Scenario: Search products by search condition using extended search
    Given the ESHOP API is available
    When I search products with extended search using condition "216-12"
    Then the response status should be 200
    And the product search results should not be empty
    And the first product should have a "RelatedProducts" field

  Scenario: Get basic product details by record ID
    Given the ESHOP API is available
    When I get basic product details for record id 5637482081
    Then the response status should be 200
    And the product response should have "RecordId" equal to 5637482081
    And the product response should have an "ItemId" field

  Scenario: Get extended product details by record ID
    Given the ESHOP API is available
    When I get extended product details for record id 5637482081
    Then the response status should be 200
    And the product response should have "RecordId" equal to 5637482081
    And the product response should have a non-empty "ProductProperties" list

  Scenario: Search products by criteria using AI-powered search
    Given the ESHOP API is available
    When I search products by criteria using condition "7005441"
    Then the response status should be 200
    And the search count should be at least 1
    And the product search results should not be empty

  Scenario: Search product by product number
    Given the ESHOP API is available
    When I search by product number "216-12"
    Then the response status should be 200
    And the product response should have "ProductNumber" equal to "216-12"

  Scenario: Get product availability classification
    Given the ESHOP API is available
    When I get availability classification for product id 5637482076
    Then the response status should be 200
    And the availability results should not be empty
    And the first availability result should have a "StockAvailabilityLabel"

  Scenario: Get scale pricing for a product
    Given the ESHOP API is available
    When I get scale pricing for product id 5637482081
    Then the response status should be 200

  Scenario: Get units of measure for a product
    Given the ESHOP API is available
    When I get units of measure for product id 5637482076
    Then the response status should be 200
    And the units of measure results should not be empty
    And the first unit should have a "Symbol"
