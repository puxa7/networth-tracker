from pytest_bdd import given, when, then, scenarios, parsers
from django.contrib.auth import get_user_model
from portfolio.models import Account, Asset
from django.urls import reverse
from decimal import Decimal


scenarios("../features/crud.feature")

@given('the user is logged in', target_fixture="user")
def user_login(client, db):
    User = get_user_model()
    user_a = User.objects.create_user(
        username="test_user", password="test_pass")
    client.force_login(user_a)
    return user_a
    
@when(parsers.parse('the user creates an account named "{account_name}"'), target_fixture="response")
def create_account(client, account_name):
    response = client.post(reverse("add_account"), data={
        "name": account_name
    })
    
    return response

@then('the response should redirect to the home page')
def redirect_home(response):
    assert response.status_code == 302
    assert response.url == reverse("home")
    
@then(parsers.parse('an account named "{account_name}" should exist for that user'))
def account_should_exist(account_name, user):
    assert Account.objects.filter(user=user, name=account_name).exists()
    
@given(parsers.parse('a logged-in user has an account with an asset named "{asset_name}"'), target_fixture="data")
def create_user_account_asset(client, db, asset_name):
    User = get_user_model()
    user_a = User.objects.create_user(username="usera", password="password_usera")
    client.force_login(user_a)
    
    account_a = Account.objects.create(name="Savings account", user=user_a)
    
    asset_a = Asset.objects.create(
        account=account_a,
        name=asset_name,
        price=Decimal("99.999999"),
        quantity=Decimal("1.000000"),
        ticker="AAPL",
        currency="USD"
    )
    
    return {"user": user_a, "account": account_a, "asset": asset_a}

@when("the user deletes the asset", target_fixture="data_response_asset")
def delete_asset(client, data):
    asset_a = data["asset"]
    pk = asset_a.pk
    
    response = client.post(reverse('delete_asset', kwargs={"pk": pk}))

    return {"response": response, "account": data["account"]}
    
@then('the response should redirect to the account detail page')
def redirect_detail_page(data_response_asset):
    
    account = data_response_asset["account"]
    response = data_response_asset["response"]
    
    assert response.status_code == 302
    assert response.url == reverse("account_detail", kwargs={"pk": account.pk})
    
@then(parsers.parse('asset "{asset_name}" should no longer exist'))
def check_no_exist(asset_name):
    assert not Asset.objects.filter(name=asset_name).exists()

@given(parsers.parse('the user has an account named "{account_name}"'), target_fixture="account")
def create_account_inside_db(account_name, user):
    account_a = Account.objects.create(name=account_name, user=user)
    return account_a

@when('the user opens the account', target_fixture="response")
def open_account(client, account):
    pk = account.pk
    return client.get(reverse('account_detail', kwargs={"pk": pk}))

@then(parsers.parse('the response status should be {status_code:d}'))
def check_status_code(status_code, response):
    assert response.status_code == status_code
    
@then(parsers.parse('the page should show the account name "{account_name_2}"'))
def check_account_name(account_name_2, response):
    assert account_name_2 == response.context["account"].name
    
@when(parsers.parse('the user renames the account "Savings" to "{new_account_name}"'), target_fixture="data_response_asset")
def rename_account(client, new_account_name, account):
    pk = account.pk
    
    response = client.post(reverse('edit_account', kwargs={"pk":pk}), data={
        "name": new_account_name,
    })
    
    return {"response": response, "account":account}
       
@then(parsers.parse('an account named "{bad_account_name}" should not exist for that user'))
def bad_account_name(bad_account_name, user):
    assert not Account.objects.filter(user=user, name=bad_account_name).exists()
    
@when('the user deletes the account', target_fixture="response")
def delete_account(client, account):
    pk = account.pk
    return client.post(reverse('delete_account', kwargs={"pk":pk}))

@when(parsers.parse('the user creates an asset named "{asset_name}"'), target_fixture="response")
def user_creates_asset(client, asset_name, account):
    account_pk = account.pk
    return client.post(reverse('account_detail', kwargs={"pk":account_pk}), data={
        "ticker": "AAPL",
        "quantity": 1,
        "name":asset_name,
        "price":Decimal("50.9"),
        "currency": "USD",
    })

@then(parsers.parse('an asset named "{asset_name_2}" should exist for that user'))
def check_asset_exist(user, asset_name_2, account):
    assert account.asset_set.filter(name=asset_name_2).exists()
    
@when(parsers.parse('the user opens the account v2'), target_fixture="response")
def open_account_v2(data, client):
    account = data["account"]
    pk = account.pk
    return client.get(reverse('account_detail', kwargs={"pk": pk}))
    
    
@then(parsers.parse('the page should show the asset name "{asset_name_3}"'))
def check_account_name(asset_name_3, response):
    assert asset_name_3 == response.context["assets"][0].name
    
@when(parsers.parse('the user renames the asset "Apple" to "{new_asset_name}"'), target_fixture="response")
def change_asset_name(new_asset_name, client, data):
    
    asset = data["asset"]
    
    asset_pk = asset.pk
    
    return client.post(reverse('edit_asset', kwargs={"pk":asset_pk}), data={
        
    })