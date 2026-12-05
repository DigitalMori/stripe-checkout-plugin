# ZenShop Stripe Checkout sample

A minimal sample plugin for [ZenShop](https://github.com/DigitalMori/ZenShop): it declares permissions and settings.

**It does not process payments** and adds nothing to the checkout. To accept payments with Stripe, use the
[Stripe plugin](https://github.com/DigitalMori/stripe-plugin).

## What it declares

| Kind | Name |
|---|---|
| Permission | `stripe_checkout:manage`, `stripe_checkout:refund` |
| Setting | `publishable_key` (text) |
| Setting | `capture_automatically` (boolean, default on) |
| Setting | `debug_logging` (boolean, default off) |

## Install

Install it from the ZenShop Workshop, or copy this repository to `app/plugins/stripe_checkout` of a ZenShop checkout.

## Release

`.github/workflows/release.yml` publishes a release when `version` in `plugin.py` has no `vX.Y.Z` tag yet: it runs
the tests against the ZenShop core (the `ZENSHOP_CORE_TOKEN` secret, read-only access to the private core
repository, is required), then creates the tag and the GitHub release. Bump `version` and push to `main` to release;
then import the tag from the ZenShop Workshop dashboard.

## Tests

Copy this repository to `app/plugins/stripe_checkout` of a ZenShop checkout, then run from the ZenShop folder:

```bash
ENVIRONMENT=development python -m pytest -p tests.conftest <path to this repository>/tests
```

## Changelog

- 1.1.1: Description and README state that this is a sample without a payment flow; obsolete `signature.json` removed.
- 1.1.0: Adds a debug logging switch and clearer settings descriptions.
- 1.0.0: Initial release.

## License

GNU Affero General Public License v3.0 (see [LICENSE](LICENSE)), the same as ZenShop.
