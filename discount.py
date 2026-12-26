def calculate_discount(price: float, discount_percent: float) -> float:
    """Return the price after deducting the discount."""

    if price < 0:
        raise ValueError("Price cannot be negative")

    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Enter discount between 0 and 100")

    discount_amount = price * discount_percent / 100
    selling_price = price - discount_amount

    return selling_price


selling_price = calculate_discount(100.0, 44.0)
print(f"Selling price is {selling_price}")