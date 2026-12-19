from app.rules import HELPERS


def _f():
    assert 'get_missing_item_refund_amount' in HELPERS, 'helper get_missing_item_refund_amount is not registered'
    return HELPERS['get_missing_item_refund_amount']['fn']


def test_get_missing_item_refund_amount_example_0():
    assert _f()(**{'item_price_cents': 1250}) == 1250

def test_get_missing_item_refund_amount_example_1():
    assert _f()(**{'item_price_cents': 899}) == 899

def test_get_missing_item_refund_amount_example_2():
    assert _f()(**{'item_price_cents': 1500}) == 1500


# --- examiner's edge cases ---
def test_refund_amount_example_values():
    assert _f()(item_price_cents=1250) == 1250
    assert _f()(item_price_cents=899) == 899
    assert _f()(item_price_cents=1500) == 1500


def test_refund_amount_zero():
    assert _f()(item_price_cents=0) == 0


def test_refund_amount_one():
    assert _f()(item_price_cents=1) == 1


def test_refund_amount_large_boundary():
    # near the 32‑bit signed int limit
    large = 2_147_483_647
    assert _f()(item_price_cents=large) == large


def test_refund_amount_negative_handling():
    try:
        result = _f()(item_price_cents=-100)
    except Exception as exc:
        # any exception is acceptable for an invalid (negative) price
        assert isinstance(exc, Exception)
    else:
        # if no exception, the function should echo the input
        assert result == -100
