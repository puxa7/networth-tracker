Feature: Portfolio value calculations and currency conversion

    Scenario: Asset total value multiplies price and quantity
        Given a user has an account 
        And the account has an asset with price "150.00" and quantity "2.5" in "USD"
        Then the asset total value should be "375.00"

    Scenario: Asset total value is zero when price is None
        Given a user has an account 
        And the account has an asset with no price and quantity "5" in "USD"
        Then the asset total value should be "0.00"

    Scenario: Account total value sums its asset
        Given a user has an account
        And the account has an asset with price "100.00" and quantity "2" in "USD"
        And the account has an asset with price "50.00" and quantity "3" in "USD"
        Then the account total value should be "350.00"

    Scenario: Home view calculates net worth across multiple currencies
        Given a user with display currency "PLN" has an account
        And the account has an asset with price "100.00" and quantity "2" in "USD"
        And the account has an asset with price "100.00" and quantity "1" in "EUR"
        And the exchange rates to "PLN" are "4.0" for "USD" and "4.5" for "EUR"
        When the user visits the home page
        Then the net worth in the response should be "1250.00"