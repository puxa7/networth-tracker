from pytest_bdd import given, when, then, scenarios, parsers
from django.contrib.auth import get_user_model
from portfolio.models import Account, Asset, UserProfile
from decimal import Decimal
from django.urls import reverse


scenarios("../features/calculations.feature")


@given('a user has an account', target_fixture="data")
def create_account(db):
    User = get_user_model()
    user_a = User.objects.create_user(
        username="usera", password="pass_usera_123")
    account_a = Account.objects.create(name="Account 1", user=user_a)

    return {"user": user_a, "account": account_a}


@given(parsers.parse('the account has an asset with price "{price}" and quantity "{quantity}" in "{currency}"'), target_fixture="asset")
def create_asset(data, price, quantity, currency):
    account_a = data["account"]

    asset_a = Asset.objects.create(
        name="Google",
        account=account_a,
        price=Decimal(price),
        quantity=Decimal(quantity),
        currency=currency,
    )

    return asset_a

@then(parsers.parse('the asset total value should be "{total_value}"'))
def check_total_value(total_value, asset):
    assert asset.total_value == Decimal(total_value)


@given(parsers.parse('the account has an asset with no price and quantity "{quantity}" in "{currency}"'), target_fixture="asset")
def asset_with_no_price(data, quantity, currency):
    account_a = data["account"]

    asset_a = Asset.objects.create(
        name="Google",
        account=account_a,
        quantity=Decimal(quantity),
        currency=currency,
    )

    return asset_a


@then(parsers.parse('the account total value should be "{total_value}"'))
def account_total_value(total_value, data):
    account_a = data["account"]
    assert account_a.total_value == Decimal(total_value)


@given(parsers.parse('a user with display currency "{display_currency}" has an account'), target_fixture="data")
def create_account_settings_pln(client, db, display_currency):
    User = get_user_model()
    user_a = User.objects.create_user(
        username="usera", password="pass_usera_123")
    account_a = Account.objects.create(name="Account 1", user=user_a)

    profile = UserProfile.objects.create(
        user=user_a,
        display_currency=display_currency
    )
    
    client.force_login(user_a)

    return {"user": user_a, "account": account_a}


@given(parsers.parse('the account has an asset with price "{asset_price}" and quantity "{asset_quantity}" in "{asset_currency}"'))
def create_asset_with_different_currency(asset_price, asset_quantity, asset_currency, data):
    account_a = data["account"]

    asset_a = Asset.objects.create(
        name="Asset 1",
        account=account_a,
        price=Decimal(asset_price),
        quantity=Decimal(asset_quantity),
        currency=asset_currency,
    )


@given(parsers.parse('the exchange rates to "{main_currency}" are "{rate_1}" for "{currency_1}" and "{rate_2}" for "{currency_2}"'))
def mock_yfinance_price(monkeypatch, main_currency, currency_1, rate_1, currency_2, rate_2):    
    pair_1 = f"{currency_1}{main_currency}=X"
    pair_2 = f"{currency_2}{main_currency}=X"

    class FakeTicker:
        def __init__(self, pair):
            
            if pair == "USDPLN=X":
                self.fast_info = {"last_price": float(rate_1)}
            elif pair == "EURPLN=X":
                self.fast_info = {"last_price": float(rate_2)}
    
    monkeypatch.setattr("portfolio.views.yf.Ticker", FakeTicker)


@when('the user visits the home page', target_fixture="response")
def home_view_request(client):
    return client.get(reverse("home"))
    

@then(parsers.parse('the net worth in the response should be "{net_worth}"'))
def check_net_worth(response, net_worth):
    assert response.status_code == 200
    assert response.context["net_worth"] == Decimal(net_worth)