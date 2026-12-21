from pytest_bdd import given, when, then, scenarios, parsers
from django.contrib.auth import get_user_model
from portfolio.models import Account, Asset
from decimal import Decimal


scenarios("../features/calculations.feature")

@given('a user has an account', target_fixture="data")
def create_account(db):
    User = get_user_model()
    user_a = User.objects.create_user(username="usera", password="pass_usera_123") 
    account_a = Account.objects.create(name="Account 1", user=user_a)
    
    return {"user": user_a, "account": account_a}
    
@given(parsers.parse('the account has an asset with price "{price}" and quantity "{quantity}" in "{currency}"'), target_fixture="asset")
def create_asset(data, price, quantity, currency):
    account_a = data["account"]
    
    asset_a = Asset.objects.create(
        name="Google",
        account=account_a,
        price=Decimal(price),
        quantity= Decimal(quantity),
        currency=currency,
    )
    
    return asset_a
    
@then(parsers.parse('the asset total value should be "{total_value}"'))
def check_total_value(total_value, asset):
    assert asset.total_value == Decimal(total_value)