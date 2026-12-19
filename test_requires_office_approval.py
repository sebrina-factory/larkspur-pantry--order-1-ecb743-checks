from app.rules import HELPERS


def _f():
    assert 'requires_office_approval' in HELPERS, 'helper requires_office_approval is not registered'
    return HELPERS['requires_office_approval']['fn']


def test_requires_office_approval_example_0():
    assert _f()(**{'customer_id': 'office-123', 'action_type': 'refund'}) == True

def test_requires_office_approval_example_1():
    assert _f()(**{'customer_id': 'office-abc', 'action_type': 'change'}) == True

def test_requires_office_approval_example_2():
    assert _f()(**{'customer_id': 'regular-456', 'action_type': 'refund'}) == False

def test_requires_office_approval_example_3():
    assert _f()(**{'customer_id': 'retail-user', 'action_type': 'change'}) == False


# --- examiner's edge cases ---
def test_requires_office_approval_exact_prefix():
    assert requires_office_approval(customer_id="office-", action_type="refund") is True


def test_requires_office_approval_boundary_case_sensitive():
    assert requires_office_approval(customer_id="OFFICE-123", action_type="refund") is False


def test_requires_office_approval_empty_customer_id():
    assert requires_office_approval(customer_id="", action_type="refund") is False


def test_requires_office_approval_non_office_prefix_boundary():
    assert requires_office_approval(customer_id="office", action_type="refund") is False
    assert requires_office_approval(customer_id="office123", action_type="refund") is False


def test_requires_office_approval_other_action_types():
    assert requires_office_approval(customer_id="office-123", action_type="skip") is False
    assert requires_office_approval(customer_id="office-123", action_type="pause") is False
    assert requires_office_approval(customer_id="office-123", action_type="cancel") is False


def test_requires_office_approval_null_action_type():
    assert requires_office_approval(customer_id="office-123", action_type="") is False
