Feature: Basic account and asset management

    # Create Account
    Scenario: Logged-in user can create an account
        Given the user is logged in
        When the user creates an account named "Savings"
        Then the response should redirect to the home page
        And an account named "Savings" should exist for that user

    # Read Account
    Scenario: Logged-in user can view their own account
        Given the user is logged in
        And the user has an account named "Savings"
        When the user opens the account
        Then the response status should be 200
        And the page should show the account name "Savings"

    # Update Account
    Scenario: Logged-in user can update their own account
        Given the user is logged in
        And the user has an account named "Savings"
        When the user renames the account "Savings" to "Funds"
        Then the response should redirect to the account detail page
        And an account named "Funds" should exist for that user
        And an account named "Savings" should not exist for that user

    # Delete Account
    Scenario: Logged-in user can delete their own account
        Given the user is logged in
        And the user has an account named "Savings"
        When the user deletes the account
        Then the response should redirect to the home page
        And an account named "Savings" should not exist for that user


    # Create Asset
    Scenario: Logged-in user can create their own asset
        Given the user is logged in
        And the user has an account named "Savings"
        When the user creates an asset named "Apple"
        Then the response status should be 302
        And an asset named "Apple" should exist for that user

    # Read Asset
    Scenario: Logged-in user can view their own asset
        Given a logged-in user has an account with an asset named "Apple"
        When the user opens the account v2
        Then the response status should be 200
        And the page should show the asset name "Apple"

    # Update Asset
    # Scenario: Logged-in user can update their own asset
    #     Given a logged-in user has an account with an asset named "Apple"
    #     When the user renames the asset "Apple" to "Google"
    #     Then the response status should be 302
    #     And an asset named "Google" should exist for that user
    #     And an asset named "Apple" should not exist for that user

    # Delete Asset
    Scenario: Logged-in user can delete their own asset
        Given a logged-in user has an account with an asset named "Apple"
        When the user deletes the asset
        Then the response should redirect to the account detail page
        And asset "Apple" should no longer exist

    