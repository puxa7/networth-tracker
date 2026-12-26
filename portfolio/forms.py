from django import forms
from portfolio.models import Account, Asset


class AccountForm(forms.ModelForm):
    class Meta:
        model = Account
        fields = ["name"]
        
        
class AssetForm(forms.ModelForm):
    class Meta:
        model = Asset
        fields = ["ticker", "quantity", "name", "price", "currency"]
        #labels = {
            #"price": "Price (leave empty to fetch)"
        #}
        widgets = {
            "ticker": forms.TextInput(attrs={
                "list": "ticker-suggestions",
                "autocomplete": "off",
            }),
        }