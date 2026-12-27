from prices import subtotal


def test_empty_order():
    assert subtotal([]) == 0


def test_multiple_items():
    assert subtotal([(1250, 2), (400, 1)]) == 2900
