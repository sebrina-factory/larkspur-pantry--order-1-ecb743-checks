from app.rules import HELPERS


def _f():
    assert 'can_swap_meal' in HELPERS, 'helper can_swap_meal is not registered'
    return HELPERS['can_swap_meal']['fn']


def test_can_swap_meal_example_0():
    assert _f()(**{'target_meal_allergens': ['gluten'], 'subscription_allergens': ['dairy']}) == True

def test_can_swap_meal_example_1():
    assert _f()(**{'target_meal_allergens': ['gluten', 'dairy'], 'subscription_allergens': ['dairy']}) == False

def test_can_swap_meal_example_2():
    assert _f()(**{'target_meal_allergens': [], 'subscription_allergens': ['nuts', 'dairy']}) == True

def test_can_swap_meal_example_3():
    assert _f()(**{'target_meal_allergens': ['nuts'], 'subscription_allergens': ['nuts']}) == False


# --- examiner's edge cases ---
def test_both_lists_empty():
    assert _f()(target_meal_allergens=[], subscription_allergens=[]) is True


def test_target_empty_subscription_nonempty():
    assert _f()(target_meal_allergens=[], subscription_allergens=["nuts", "dairy"]) is True


def test_subscription_empty_target_nonempty():
    assert _f()(target_meal_allergens=["gluten"], subscription_allergens=[]) is True


def test_single_allergen_match():
    assert _f()(target_meal_allergens=["nuts"], subscription_allergens=["nuts"]) is False


def test_single_allergen_no_match():
    assert _f()(target_meal_allergens=["gluten"], subscription_allergens=["nuts"]) is True


def test_multiple_allergens_some_overlap():
    assert _f()(target_meal_allergens=["gluten", "dairy"], subscription_allergens=["dairy", "nuts"]) is False


def test_multiple_allergens_no_overlap():
    assert _f()(target_meal_allergens=["gluten", "soy"], subscription_allergens=["nuts", "dairy"]) is True


def test_duplicate_allergen_in_target():
    assert _f()(target_meal_allergens=["nuts", "nuts"], subscription_allergens=["nuts"]) is False


def test_duplicate_allergen_in_subscription():
    assert _f()(target_meal_allergens=["nuts"], subscription_allergens=["nuts", "nuts"]) is False


def test_case_sensitivity_allergens():
    # Assuming allergen strings are case‑sensitive
    assert _f()(target_meal_allergens=["Gluten"], subscription_allergens=["gluten"]) is True


def test_non_string_allergen_elements():
    # Non‑string elements should be compared by equality; here they do not match
    assert _f()(target_meal_allergens=[1, 2], subscription_allergens=[2, 3]) is False


def test_target_allergen_is_none():
    # None is a valid list element; it does not match any string allergen
    assert _f()(target_meal_allergens=[None], subscription_allergens=["nuts"]) is True


def test_subscription_allergen_is_none():
    # None in subscription should block None in target
    assert _f()(target_meal_allergens=[None], subscription_allergens=[None]) is False


def test_large_number_of_allergens_no_overlap():
    target = [f"allergen{i}" for i in range(1000)]
    subscription = [f"other{i}" for i in range(1000)]
    assert _f()(target_meal_allergens=target, subscription_allergens=subscription) is True


def test_large_number_of_allergens_with_one_overlap():
    target = [f"allergen{i}" for i in range(1000)]
    subscription = [f"allergen500"] + [f"other{i}" for i in range(999)]
    assert _f()(target_meal_allergens=target, subscription_allergens=subscription) is False
