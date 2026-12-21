Feature: Basic account and asset management

    Scenario: Logged-in user can create an account
        Given the user is logged in
        When the user creates an account named "Savings"
        Then the response should redirect to the home page
        And an account named "Savings" should exist for that user

    Scenario: Logged-in user can delete their own asset
        Given a logged-in user has an account with an asset named "Apple"
        When the user deletes the asset
        Then the response should redirect to the account detail page
        And asset "Apple" should no longer exist