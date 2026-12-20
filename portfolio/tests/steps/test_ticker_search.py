from pytest_bdd import given, when, then, scenarios, parsers
from django.contrib.auth import get_user_model
from django.urls import reverse


scenarios("../features/ticker_search.feature")

@given('the user is logged in')
def user_login(client, db):
    User = get_user_model()
    user_a = User.objects.create_user(username="user_a", password="password123")
    client.force_login(user_a)

@given('the ticker search endpoint is available', target_fixture="search_url")
def ticker_available():
    return reverse("search_tickers")

@when(parsers.parse('I search for ticker "{ticker}"'), target_fixture="response")
def search_for_ticker(client, search_url, ticker):
    return client.get(search_url, {"q": ticker})

@then(parsers.parse('the response status code should be {status_code:d}'))
def compare_status_code(response, status_code):
    assert response.status_code == status_code
    
@then('the results list should be empty')
def empty_list(response):
    data = response.json()
    assert data.get("results") == []
    
@given('the user is not logged in')
def login():
    pass
    