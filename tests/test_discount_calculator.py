from main import (
    Product,
    PercentageDiscount,
    FixedAmountDiscount,
    PremiumUserDiscount,
    DiscountEngine,
)


def test_percentage_discount():
    product = Product("Mouse", 100)
    discount = PercentageDiscount(10)

    assert discount.apply_discount(product) == 90


def test_fixed_amount_discount():
    product = Product("Keyboard", 100)
    discount = FixedAmountDiscount(15)

    assert discount.apply_discount(product) == 85


def test_premium_user_discount():
    product = Product("Headphones", 100)
    discount = PremiumUserDiscount()

    assert discount.is_applicable(product, "premium") is True
    assert discount.apply_discount(product) == 80


def test_discount_engine_returns_best_price():
    product = Product("Wireless Mouse", 50)

    strategies = [
        PercentageDiscount(10),
        FixedAmountDiscount(5),
        PremiumUserDiscount(),
    ]

    engine = DiscountEngine(strategies)

    assert engine.calculate_best_price(product, "premium") == 40
