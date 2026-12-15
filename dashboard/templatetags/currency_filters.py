from decimal import Decimal, InvalidOperation

from django import template
from django.contrib.humanize.templatetags.humanize import intcomma

register = template.Library()


def _to_decimal(value):
    try:
        return Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError):
        return Decimal('0')


@register.simple_tag
def display_amount(value, currency, usd_rate):
    """
    Render a USD monetary value.

    Usage in templates:
        {% display_amount stats.balance user_currency usd_rate %}

    Amounts are stored and displayed in USD. The extra arguments are retained
    for compatibility with existing templates.
    """
    amount = _to_decimal(value)
    formatted = amount.quantize(Decimal('0.01'))
    return f'${intcomma(formatted)}'


@register.simple_tag
def currency_symbol(currency):
    """Return the site-wide currency symbol."""
    return '$'
