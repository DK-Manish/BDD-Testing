Feature: General Channel and Organization APIs
  As an ESHOP user
  I want to retrieve channel information and manage my organization context
  So that the correct customer scope is established before any commerce operations

  Scenario: Get current channel information
    Given the ESHOP API is available
    When I call GetCurrentChannel
    Then the response status should be 200
    And the response should contain a channel with an "OperatingUnitNumber"

  Scenario: Get active organization for the authenticated user
    Given the ESHOP API is available
    When I call GetActiveOrganization
    Then the response status should be 200
    And the response should contain an active organization with a "CustomerAccountNumber"

  Scenario: Activate organization for the authenticated user
    Given the ESHOP API is available
    When I activate the organization with the following details:
      | externalIdentityId                          | externalIdentityIssuer                                                                                          | customerId |
      | o1IJx9wtKTgyrkgSpAIXOGEdPTlPS1J2BpYGKf9NjpI | https://4c33efeb-6174-47ff-a38e-f3aec808a3cd.ciamlogin.com/4c33efeb-6174-47ff-a38e-f3aec808a3cd/v2.0 | CU0001837  |
    Then the response status should be 200
    And the organization should be activated successfully
