"""Checks every customer settings file before a change can be merged."""
import re
import sys
from pathlib import Path

import yaml

REQUIRED = {"name", "country", "language", "pickup_cutoff", "delivery_days", "notifications", "contact_team"}
COUNTRIES = {"IT", "FR", "ES", "DE", "AT"}
LANGUAGES = {"it", "fr", "es", "de", "en"}
DAYS = {"mon", "tue", "wed", "thu", "fri", "sat"}
CHANNELS = {"email", "sms", "whatsapp"}
TIME = re.compile(r"^([01]\d|2[0-3]):[0-5]\d$")


def check(path: Path) -> list[str]:
    data = yaml.safe_load(path.read_text()) or {}
    errors = [f"missing field: {field}" for field in sorted(REQUIRED - data.keys())]
    if data.get("country") not in COUNTRIES:
        errors.append(f"unknown country: {data.get('country')}")
    if data.get("language") not in LANGUAGES:
        errors.append(f"unknown language: {data.get('language')}")
    if not TIME.match(str(data.get("pickup_cutoff", ""))):
        errors.append('pickup_cutoff must be a quoted time, for example "17:00"')
    if not set(data.get("delivery_days", [])) <= DAYS:
        errors.append("delivery_days can only use mon to sat")
    if not set(data.get("notifications", [])) <= CHANNELS:
        errors.append("notifications can only be email, sms or whatsapp")
    return [f"{path}: {error}" for error in errors]


def main() -> int:
    errors = [error for path in sorted(Path("customers").glob("*.yaml")) for error in check(path)]
    for error in errors:
        print(error)
    if not errors:
        print("All customer settings are valid.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
