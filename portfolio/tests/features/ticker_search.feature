Feature: Ticker search suggestions

    Scenario: Too short search query returns no results
        Given the user is logged in
        And the ticker search endpoint is available
        When I search for ticker "A"
        Then the response status code should be 200
        And the results list should be empty

    Scenario: Unauthenticated user cannot access protected endpoint
        Given the user is not logged in
        And the ticker search endpoint is available
        When I search for ticker "AAPL"
        Then the response status code should be 302