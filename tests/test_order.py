from app.order import calculate_order_total


def test_calculate_order_total():
    prices = [20.0, 35.5, 14.5]
    assert calculate_order_total(prices) == 70.0


def test_empty_order():
    prices = []
    assert calculate_order_total(prices) == 0