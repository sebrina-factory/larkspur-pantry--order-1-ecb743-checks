from app.rules import HELPERS


def _f():
    assert 'is_tuesday_cutoff_met' in HELPERS, 'helper is_tuesday_cutoff_met is not registered'
    return HELPERS['is_tuesday_cutoff_met']['fn']


def test_is_tuesday_cutoff_met_example_0():
    assert _f()(**{'day_of_week': 'Saturday', 'hour': 12, 'minute': 0}) == True

def test_is_tuesday_cutoff_met_example_1():
    assert _f()(**{'day_of_week': 'Sunday', 'hour': 17, 'minute': 59}) == True

def test_is_tuesday_cutoff_met_example_2():
    assert _f()(**{'day_of_week': 'Sunday', 'hour': 18, 'minute': 0}) == False

def test_is_tuesday_cutoff_met_example_3():
    assert _f()(**{'day_of_week': 'Monday', 'hour': 10, 'minute': 0}) == False


# --- examiner's edge cases ---
def test_before_cutoff_on_saturday():
    assert _f()(day_of_week="Saturday", hour=12, minute=0) is True


def test_before_cutoff_on_sunday_just_before_limit():
    assert _f()(day_of_week="Sunday", hour=17, minute=59) is True


def test_at_cutoff_time_is_not_met():
    assert _f()(day_of_week="Sunday", hour=18, minute=0) is False


def test_just_after_cutoff_time_is_not_met():
    assert _f()(day_of_week="Sunday", hour=18, minute=1) is False


def test_day_after_cutoff_on_monday():
    assert _f()(day_of_week="Monday", hour=10, minute=0) is False


def test_midnight_at_start_of_cutoff_day_is_met():
    assert _f()(day_of_week="Sunday", hour=0, minute=0) is True


def test_last_minute_of_previous_day_is_met():
    assert _f()(day_of_week="Saturday", hour=23, minute=59) is True
