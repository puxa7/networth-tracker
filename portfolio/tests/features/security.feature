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
    