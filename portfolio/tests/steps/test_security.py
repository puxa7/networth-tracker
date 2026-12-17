from pytest_bdd import given, when, then, scenarios, parsers
from django.urls import reverse


scenarios("../features/security.feature")

@given('the user is not logged in')
def login():
    pass

@when(parsers.parse('I request the view {view_name}'), target_fixture="response")
def request_the_view(client, view_name):
    return client.get(reverse(view_name))

@then(parsers.parse('the response status code should be {status_code:d}'))
def code_ceck(response, status_code):
    assert response.status_code == status_code
    
@when(parsers.parse('I request the URL {url}'), target_fixture="response")
def request_the_url(client, url):
    return client.get(url)