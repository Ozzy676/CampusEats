# Assigned File
"""Menu data and item lookups."""

MENU = {
    "coffee": 2.50,
    "sandwich": 3.75,
    "muffin": 1.80,
    "juice": 2.00,
    "tea": 1.90,
    "salad": 4.20,
}

CATEGORY = {
    "coffee": "drink",
    "tea": "drink",
    "juice": "drink",
    "sandwich": "food",
    "muffin": "food",
    "salad": "food",
}

# Label thresholds in GBP: above PREMIUM_PRICE_THRESHOLD is "(premium)", above
# STANDARD_PRICE_THRESHOLD is unlabelled, and anything at or below it is "(value)".
PREMIUM_PRICE_THRESHOLD = 3
STANDARD_PRICE_THRESHOLD = 2


def describe_item(name, want="price", discount=None):
    """Dispatch on the `want` code to the matching single-purpose helper.

    Returns None for an unrecognised `want` code.
    """
    n = name.lower()
    if want == "price":
        return _describe_price(n, discount)
    if want == "category":
        return _describe_category(n)
    if want == "is_drink":
        return _describe_is_drink(n)
    if want == "vat":
        return _describe_vat(n)
    if want == "label":
        return _describe_label(name, n)
    return None


def _describe_price(n, discount):
    if n not in MENU:
        return 0.0
    p = MENU[n]
    if discount == "student":
        return round(p * 0.8, 2)
    if discount == "staff":
        return round(p * 0.85, 2)
    return p


def _describe_category(n):
    return CATEGORY.get(n, "unknown")


def _describe_is_drink(n):
    return CATEGORY.get(n) == "drink"


def _describe_vat(n):
    # drinks are zero-rated; food is standard-rated at 20%
    if CATEGORY.get(n) == "food":
        return 0.0
    return 0.20


def _describe_label(name, n):
    if n not in MENU:
        return "Unknown item"
    p = MENU[n]
    if p > PREMIUM_PRICE_THRESHOLD:
        return name.title() + " (premium)"
    if p > STANDARD_PRICE_THRESHOLD:
        return name.title()
    return name.title() + " (value)"


def get_price(name):
    """Return the item's price, or raise KeyError if the item is not on the menu."""
    return describe_item(name, "price")


def is_drink(name: str = None):
    return describe_item(name, "is_drink")


def category_of(name: str = None):
    return describe_item(name, "category")
