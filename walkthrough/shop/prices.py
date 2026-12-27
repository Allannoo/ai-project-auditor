def subtotal(lines):
    """Return the order subtotal in cents."""
    return sum(price * count for price, count in lines)
