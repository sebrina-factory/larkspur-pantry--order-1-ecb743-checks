from app.rules import HELPERS


def _f():
    assert 'determine_spoiled_item_action' in HELPERS, 'helper determine_spoiled_item_action is not registered'
    return HELPERS['determine_spoiled_item_action']['fn']


def test_determine_spoiled_item_action_example_0():
    assert _f()(**{'has_photo': True, 'item_price_cents': 1400}) == {'action': 'issue_credit', 'amount_cents': 1400}

def test_determine_spoiled_item_action_example_1():
    assert _f()(**{'has_photo': False, 'item_price_cents': 1400}) == {'action': 'ask_for_photo', 'amount_cents': 0}

def test_determine_spoiled_item_action_example_2():
    assert _f()(**{'has_photo': True, 'item_price_cents': 950}) == {'action': 'issue_credit', 'amount_cents': 950}

def test_determine_spoiled_item_action_example_3():
    assert _f()(**{'has_photo': False, 'item_price_cents': 950}) == {'action': 'ask_for_photo', 'amount_cents': 0}


# --- examiner's edge cases ---
def test_spoiled_with_photo_zero_price():
    _f = determine_spoiled_item_action
    result = _f(has_photo=True, item_price_cents=0)
    assert result == {"action": "issue_credit", "amount_cents": 0}


def test_spoiled_without_photo_zero_price():
    _f = determine_spoiled_item_action
    result = _f(has_photo=False, item_price_cents=0)
    assert result == {"action": "ask_for_photo", "amount_cents": 0}


def test_spoiled_with_photo_min_positive_price():
    _f = determine_spoiled_item_action
    result = _f(has_photo=True, item_price_cents=1)
    assert result == {"action": "issue_credit", "amount_cents": 1}


def test_spoiled_without_photo_min_positive_price():
    _f = determine_spoiled_item_action
    result = _f(has_photo=False, item_price_cents=1)
    assert result == {"action": "ask_for_photo", "amount_cents": 0}


def test_spoiled_with_photo_typical_price():
    _f = determine_spoiled_item_action
    result = _f(has_photo=True, item_price_cents=1400)
    assert result == {"action": "issue_credit", "amount_cents": 1400}


def test_spoiled_without_photo_typical_price():
    _f = determine_spoiled_item_action
    result = _f(has_photo=False, item_price_cents=1400)
    assert result == {"action": "ask_for_photo", "amount_cents": 0}


def test_spoiled_with_photo_another_price():
    _f = determine_spoiled_item_action
    result = _f(has_photo=True, item_price_cents=950)
    assert result == {"action": "issue_credit", "amount_cents": 950}


def test_spoiled_without_photo_another_price():
    _f = determine_spoiled_item_action
    result = _f(has_photo=False, item_price_cents=950)
    assert result == {"action": "ask_for_photo", "amount_cents": 0}


def test_spoiled_with_photo_large_price():
    _f = determine_spoiled_item_action
    result = _f(has_photo=True, item_price_cents=10_000_000)
    assert result == {"action": "issue_credit", "amount_cents": 10_000_000}


def test_spoiled_without_photo_large_price():
    _f = determine_spoiled_item_action
    result = _f(has_photo=False, item_price_cents=10_000_000)
    assert result == {"action": "ask_for_photo", "amount_cents": 0}
