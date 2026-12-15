"""Minimal server-side PayPal Orders API client for registration checkout."""
import logging

import requests
from django.conf import settings

logger = logging.getLogger(__name__)


def _base_url():
    return ('https://api-m.paypal.com' if settings.PAYPAL_MODE == 'live'
            else 'https://api-m.sandbox.paypal.com')


def _access_token():
    if not settings.PAYPAL_CLIENT_ID or not settings.PAYPAL_CLIENT_SECRET:
        return None
    try:
        response = requests.post(
            f'{_base_url()}/v1/oauth2/token', auth=(settings.PAYPAL_CLIENT_ID, settings.PAYPAL_CLIENT_SECRET),
            data={'grant_type': 'client_credentials'}, timeout=20,
        )
        return response.json().get('access_token') if response.ok else None
    except requests.RequestException:
        logger.exception('Could not obtain a PayPal access token.')
        return None


def create_order(amount, return_url, cancel_url):
    token = _access_token()
    if not token:
        return None, None
    try:
        response = requests.post(
            f'{_base_url()}/v2/checkout/orders',
            headers={'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'},
            json={
                'intent': 'CAPTURE',
                'purchase_units': [{'description': 'Account registration', 'amount': {
                    'currency_code': 'USD', 'value': f'{amount:.2f}'}}],
                'application_context': {'return_url': return_url, 'cancel_url': cancel_url,
                                        'user_action': 'PAY_NOW'},
            }, timeout=20,
        )
        data = response.json()
        approval_url = next((link['href'] for link in data.get('links', []) if link.get('rel') == 'approve'), None)
        if response.ok and data.get('id') and approval_url:
            return data['id'], approval_url
        return None, None
    except requests.RequestException:
        logger.exception('Could not create PayPal order.')
        return None, None


def capture_order(order_id):
    token = _access_token()
    if not token:
        return False
    try:
        response = requests.post(
            f'{_base_url()}/v2/checkout/orders/{order_id}/capture',
            headers={'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'}, timeout=20,
        )
        return response.ok and response.json().get('status') == 'COMPLETED'
    except requests.RequestException:
        logger.exception('Could not capture PayPal order.')
        return False
