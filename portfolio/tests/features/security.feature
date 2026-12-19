Feature: protected views require authentication

    Scenario Outline: Unauthenticated user is redirecred from protected view without parameters
        Given the user is not logged in
        When I request the view <view_name>
        Then the response status code should be 302  

    Examples:
        | view_name |
        | home |
        | add_account |
        | refresh_prices |
        | settings |
        | delete_user |
        | search_tickers |

    Scenario Outline: Unauthenticated user is redirecred from protected URL with parameters
        Given the user is not logged in
        When I request the URL <url>
        Then the response status code should be 302  

    Examples:
        | url |
        | /accounts/1/ |
        | /accounts/1/edit/ |
        | /accounts/1/delete/ |
        | /assets/1/edit-quantity/ |
        | /assets/1/delete/ |
        | /accounts/1/refresh-prices/ |
        | /asset/1/edit/ |

    Scenario Outline: POST-only views reject GET requests
        Given the user is logged in
        When I request the POST URL <url>
        Then the response status code should be 405 

    Examples:
        | url |
        | /refresh-prices/ |
        | /accounts/1/edit/ |
        | /settings/delete-account/ |
        | /accounts/1/delete/ |
        | /assets/1/edit-quantity/ |
        | /assets/1/delete/ |
        | /accounts/1/refresh-prices/ |
        | /asset/1/edit/ |

    Scenario: Refreshing prices only updates the logged-in user's assets
        Given user A and user B each one own an asset with initial price "100.000000"
        And the price provider returns "250.00"
        When user A requests "refresh_prices" via URL
        Then the response status code should be 302  
        And user A asset price should be 250.000000
        And user B asset price should be 100.000000

    Scenario Outline: User A cannot access of modify User B account or asset 
        Given user A is logged in and user B owns an account with an asset
        When user A sends a <method> request to user B's <resource> endpoint <url_name>
        Then the response status code should be 404
        And users B's account and asset should remain unchanged

        Examples:
        | method | resource   | url_name               |
        | GET    | account    | account_detail         |
        | POST   | account    | account_detail         |
        | POST   | asset      | edit_asset             |
        | POST   | account    | edit_account           |
        | POST   | account    | delete_account         |
        | POST   | asset      | delete_asset           |
        | POST   | account    | refresh_account_prices |
