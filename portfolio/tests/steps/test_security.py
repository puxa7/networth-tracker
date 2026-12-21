from pytest_bdd import given, when, then, scenarios, parsers
from django.urls import reverse
from django.contrib.auth import get_user_model
from portfolio.models import Account, Asset
from decimal import Decimal


scenarios("../features/security.feature")


@given('the user is not logged in')
def login():
    pass


@when(parsers.parse('I request the view {view_name}'), target_fixture="response")
def request_the_view(client, view_name):
    return client.get(reverse(view_name))


@then(parsers.parse('the response status code should be {status_code:d}'))
def code_check(response, status_code):
    assert response.status_code == status_code


@when(parsers.parse('I request the URL {url}'), target_fixture="response")
def request_the_url(client, url):
    return client.get(url)


@given('the user is logged in')
def user_login(client, db):
    User = get_user_model()
    user_a = User.objects.create_user(
        username="test_user", password="test_pass")
    client.force_login(user_a)


@when(parsers.parse('I request the POST URL {url}'), target_fixture="response")
def request_post_url(client, url):
    return client.get(url)


@given(parsers.parse('user A and user B each one own an asset with initial price "{initial_price}"'), target_fixture="assets")
def set_initial_price(initial_price, db, client):
    User = get_user_model()
    user_a = User.objects.create_user(
        username="usera", password="password_user_a")
    user_b = User.objects.create_user(
        username="userb", password="password_user_b")

    account_b = Account.objects.create(user=user_b, name="accountb")
    asset_b = Asset.objects.create(
        name="assetb",
        ticker="GOOG",
        price=Decimal(initial_price),
        quantity=Decimal("1.000000"),
        currency="USD",
        account=account_b,
    )

    account_a = Account.objects.create(user=user_a, name="accounta")
    asset_a = Asset.objects.create(
        name="asseta",
        ticker="GOOG",
        price=Decimal(initial_price),
        quantity=Decimal("1.000000"),
        currency="USD",
        account=account_a,
    )

    client.force_login(user_a)

    return {"asset_a": asset_a, "asset_b": asset_b}


@given(parsers.parse('the price provider returns "{returned_price}"'))
def mock_yfinance_price(monkeypatch, returned_price):
    class FakeTicker:
        def __init__(self, symbol):
            self.fast_info = {"last_price": float(returned_price)}

    monkeypatch.setattr("portfolio.views.yf.Ticker", FakeTicker)


@when(parsers.parse('user A requests "{view}" via URL'), target_fixture="response")
def user_a_refresh_prices(client, view):
    return client.post(reverse(view))


@then(parsers.parse('user {user} asset price should be {final_price}'))
def price_compare(final_price, assets, user):
    if user == 'A':
        asset = "asset_a"
    if user == 'B':
        asset = "asset_b"

    assets[asset].refresh_from_db()
    assert Decimal(final_price) == assets[asset].price


@given('user A is logged in and user B owns an account with an asset', target_fixture="idor_data")
def create_users(client, db):
    User = get_user_model()
    user_a = User.objects.create_user(
        username="usera", password="password_user_a")
    user_b = User.objects.create_user(
        username="userb", password="password_user_b")
    
    client.force_login(user_a)
    
    account_b = Account.objects.create(user=user_b, name="accountb")
    asset_b = Asset.objects.create(
        name="assetb",
        ticker="GOOG",
        price=Decimal("50.000000"),
        quantity=Decimal("1.000000"),
        currency="USD",
        account=account_b,
    )
    return {"account_b": account_b, "asset_b": asset_b}

@when(parsers.parse('user A sends a {method} request to user B\'s {resource} endpoint {url_name}'), target_fixture="response")
def send_request(client, method, resource, url_name, idor_data):
    
    account_or_asset = "account_b" if resource == "account" else "asset_b"
    
    account_b = idor_data[account_or_asset]
    pk = account_b.pk
    url = reverse(url_name, kwargs={"pk": pk})
    
    if method == "GET":
        response = client.get(url)
    elif method == "POST":
        response = client.post(url, data={
            "name": "hack_name",
            "price": "1.234567",
            "quantity": "9.876543",
            "ticker": "hack", 
        })
        
    return response

@then("users B's account and asset should remain unchanged")
def check_user_b_changes(idor_data):
    
    account_b_id = idor_data["account_b"].id
    account_from_db = Account.objects.get(id=account_b_id)
 
    asset_b_id = idor_data["asset_b"].id
    asset_from_db = Asset.objects.get(id=asset_b_id)
    
    assert account_from_db.name == "accountb"
    assert asset_from_db.name == "assetb"
    assert asset_from_db.price == Decimal("50.000000")
    assert asset_from_db.quantity == Decimal("1.000000")
    assert asset_from_db.ticker == "GOOG"