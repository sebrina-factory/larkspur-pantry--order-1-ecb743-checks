from app.rules import HELPERS


def _f():
    assert 'is_saturday_cutoff_met' in HELPERS, 'helper is_saturday_cutoff_met is not registered'
    return HELPERS['is_saturday_cutoff_met']['fn']


def test_is_saturday_cutoff_met_example_0():
    assert _f()(**{'day_of_week': 'Wednesday', 'hour': 12, 'minute': 0}) == True

def test_is_saturday_cutoff_met_example_1():
    assert _f()(**{'day_of_week': 'Thursday', 'hour': 17, 'minute': 59}) == True

def test_is_saturday_cutoff_met_example_2():
    assert _f()(**{'day_of_week': 'Thursday', 'hour': 18, 'minute': 0}) == False

def test_is_saturday_cutoff_met_example_3():
    assert _f()(**{'day_of_week': 'Friday', 'hour': 10, 'minute': 0}) == False


# --- examiner's edge cases ---
def test_midweek_days_before_cutoff():
    # Monday, Tuesday, Wednesday at various times should be True
    assert _f()(day_of_week="Monday", hour=0, minute=0) is True
    assert _f()(day_of_week="Tuesday", hour=12, minute=30) is True
    assert _f()(day_of_week="Wednesday", hour=23, minute=59) is True


def test_thursday_just_before_cutoff():
    # Thursday before 18:00 should be True
    assert _f()(day_of_week="Thursday", hour=0, minute=0) is True
    assert _f()(day_of_week="Thursday", hour=17, minute=59) is True


def test_thursday_at_exact_cutoff():
    # Exactly at 18:00 is not allowed
    assert _f()(day_of_week="Thursday", hour=18, minute=0) is False


def test_thursday_just_after_cutoff():
    # Any time after 18:00 on Thursday should be False
    assert _f()(day_of_week="Thursday", hour=18, minute=1) is False
    assert _f()(day_of_week="Thursday", hour=23, minute=59) is False


def test_weekend_and_post_cutoff_days():
    # Friday, Saturday, Sunday are all after the cutoff
    for d in ("Friday", "Saturday", "Sunday"):
        assert _f()(day_of_week=d, hour=12, minute=0) is False


def test_invalid_day_name():
    # Unrecognised day strings should be treated as not meeting the cutoff
    assert _f()(day_of_week="Funday", hour=12, minute=0) is False


def test_case_sensitivity_on_day_name():
    # Lower‑case day names are not accepted (strict string match)
    assert _f()(day_of_week="monday", hour=12, minute=0) is False
