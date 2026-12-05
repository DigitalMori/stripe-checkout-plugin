"""Stripe Checkout sample plugin: metadata, permissions and settings.

Run from a ZenShop checkout: install the plugin as app/plugins/stripe_checkout and run pytest on this file.
"""

from app.core.plugin_contracts import BasePlugin
from app.plugins.stripe_checkout.plugin import StripeCheckoutPlugin


def test_metadata():
    plugin = StripeCheckoutPlugin()
    assert isinstance(plugin, BasePlugin)
    assert plugin.id == "stripe_checkout" and plugin.version == "1.1.1"


def test_does_not_claim_to_take_payments():
    plugin = StripeCheckoutPlugin()
    assert "does not process payments" in plugin.description.lower()
    assert not getattr(plugin, "provides_payment_method", False)


def test_permissions_belong_to_the_plugin():
    codes = [p["code"] for p in StripeCheckoutPlugin().get_permissions()]
    assert codes == ["stripe_checkout:manage", "stripe_checkout:refund"]


def test_settings_schema():
    fields = {f["key"]: f for f in StripeCheckoutPlugin().get_extra_settings_schema()}
    assert set(fields) == {"publishable_key", "capture_automatically", "debug_logging"}
    assert fields["capture_automatically"]["default"] is True and fields["debug_logging"]["default"] is False
