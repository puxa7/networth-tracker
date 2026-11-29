from django.contrib import admin
from .models import Account, Asset, UserProfile


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ["name", "user"]
    
@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):
    list_display = ["name", "ticker", "price", "quantity", "currency", "account"]

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ["user", "display_currency"]