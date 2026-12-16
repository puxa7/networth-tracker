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