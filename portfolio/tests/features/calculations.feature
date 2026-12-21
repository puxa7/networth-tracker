Feature: Portfolio value calculations and currency conversion

    Scenario: Asset total value multiplies price and quantity
        Given a user has an account 
        And the account has an asset with price "150.00" and quantity "2.5" in "USD"
        Then the asset total value should be "375.00"