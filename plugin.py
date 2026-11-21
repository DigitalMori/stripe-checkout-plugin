"""Stripe Checkout: Accept cards, Apple Pay, Google Pay and SEPA debit with a single hosted checkout."""

from typing import Any, Dict, List

from app.core.plugin_contracts import BasePlugin


class StripeCheckoutPlugin(BasePlugin):
    id = "stripe_checkout"
    name = "Stripe Checkout"
    version = "1.1.0"
    description = "Accept cards, Apple Pay, Google Pay and SEPA debit with a single hosted checkout."
    author = "acme_labs"

    def get_permissions(self) -> List[Dict[str, str]]:
        return [
            {"code": "stripe_checkout:manage", "description": "Configure Stripe keys and payment methods"},
            {"code": "stripe_checkout:refund", "description": "Issue refunds"},
        ]

    def get_extra_settings_schema(self) -> List[Dict[str, Any]]:
        return [
            {"key": "publishable_key", "label": "Publishable key", "type": "text", "default": "", "description": "Starts with pk_live_ or pk_test_."},
            {"key": "capture_automatically", "label": "Capture automatically", "type": "boolean", "default": True, "description": "Charge the card as soon as the order is placed."},
            {"key": "debug_logging", "label": "Debug logging", "type": "boolean", "default": False, "description": "Write detailed diagnostics to the application log."},
        ]
