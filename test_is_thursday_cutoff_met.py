from app.rules import HELPERS


def _f():
    assert 'is_thursday_cutoff_met' in HELPERS, 'helper is_thursday_cutoff_met is not registered'
    return HELPERS['is_thursday_cutoff_met']['fn']


def test_is_thursday_cutoff_met_example_0():
    assert _f()(**{'day_of_week': 'Monday', 'hour': 12, 'minute': 0}) == True

def test_is_thursday_cutoff_met_example_1():
    assert _f()(**{'day_of_week': 'Tuesday', 'hour': 17, 'minute': 59}) == True

def test_is_thursday_cutoff_met_example_2():
    assert _f()(**{'day_of_week': 'Tuesday', 'hour': 18, 'minute': 0}) == False

def test_is_thursday_cutoff_met_example_3():
    assert _f()(**{'day_of_week': 'Wednesday', 'hour': 10, 'minute': 0}) == False


# --- examiner's edge cases ---
def test_before_cutoff_day():
    # Any time on Monday should be accepted
    assert _f()(day_of_week="Monday", hour=0, minute=0) is True
    assert _f()(day_of_week="Monday", hour=23, minute=59) is True


def test_on_cutoff_day_before_time():
    # Tuesday before 18:00 is accepted
    assert _f()(day_of_week="Tuesday", hour=0, minute=0) is True
    assert _f()(day_of_week="Tuesday", hour=17, minute=59) is True
    assert _f()(day_of_week="Tuesday", hour=12, minute=30) is True


def test_on_cutoff_day_exact_time():
    # Exactly at 18:00 on Tuesday is NOT accepted
    assert _f()(day_of_week="Tuesday", hour=18, minute=0) is False


def test_on_cutoff_day_after_time():
    # Any time after 18:00 on Tuesday is NOT accepted
    assert _f()(day_of_week="Tuesday", hour=18, minute=1) is False
    assert _f()(day_of_week="Tuesday", hour=19, minute=0) is False
    assert _f()(day_of_week="Tuesday", hour=23, minute=59) is False


def test_day_after_cutoff():
    # Wednesday (and any later day) should always be rejected
    assert _f()(day_of_week="Wednesday", hour=0, minute=0) is False
    assert _f()(day_of_week="Wednesday", hour=12, minute=0) is False
    assert _f()(day_of_week="Thursday", hour=10, minute=15) is False
    assert _f()(day_of_week="Friday", hour=23, minute=59) is False


def test_boundary_zero_values():
    # Zero hour/minute on a valid pre‑cutoff day
    assert _f()(day_of_week="Monday", hour=0, minute=0) is True
    # Zero minute on the last allowed minute before cutoff
    assert _f()(day_of_week="Tuesday", hour=17, minute=0) is True


def test_invalid_day_string():
    # Unexpected day strings should be treated as after cutoff (conservative default)
    assert _f()(day_of_week="Funday", hour=12, minute=0) is False
    assert _f()(day_of_week="", hour=12, minute=0) is False
