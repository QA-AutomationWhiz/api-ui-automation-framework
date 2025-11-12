Feature: Form Submission and API Validation

  Scenario: User submits form and API returns correct data
    Given I am on the demo form page
    When I submit the form with name "Alice" and email "alice@test.com"
    Then the API response should contain name "Alice" and email "alice@test.com"