from decimal import Decimal
from django import template

register = template.Library()

@register.filter
def spaced(value, decimals=2):
    try:
        d = Decimal(str(value))
    except Exception:
        return value
    text = f"{d:,.{int(decimals)}f}"
    return text.replace(",", "\u00a0")