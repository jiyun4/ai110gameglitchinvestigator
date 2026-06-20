"""Tests targeting the scoring logic invoked right after the
"# FIXME: Logic breaks here" comment in app.py (line 105), which calls
update_score(...). These pin the *expected* behaviour, so they fail on the
current glitchy implementation in logic_utils.py.
"""

from logic_utils import update_score


def test_wrong_guess_never_increases_score():
    """A wrong guess must never *add* points.

    GLITCH: update_score("Too High", even attempt) returns +5, rewarding
    the player for guessing wrong.
    """
    start = 100

    # Odd attempt: penalised (-5) as expected.
    assert update_score(start, "Too High", attempt_number=1) <= start

    # Even attempt: currently rewarded (+5) -- this is the glitch.
    assert update_score(start, "Too High", attempt_number=2) <= start


def test_too_high_and_too_low_are_symmetric():
    """A wrong guess should cost the same regardless of direction.

    GLITCH: "Too Low" always subtracts 5, but "Too High" flips sign on
    even attempts, so the two paths disagree on even attempts.
    """
    high = update_score(100, "Too High", attempt_number=2)
    low = update_score(100, "Too Low", attempt_number=2)
    assert high == low


def test_first_attempt_win_scores_the_maximum():
    """Winning on the first try should award the most points.

    GLITCH: points = 100 - 10 * (attempt_number + 1) has an off-by-one,
    so a 1st-attempt win yields 80 instead of the full 100.
    """
    first = update_score(0, "Win", attempt_number=1)
    second = update_score(0, "Win", attempt_number=2)

    # Winning sooner should never score less than winning later.
    assert first >= second
    # And the best possible win should be worth the full 100 points.
    assert first == 100
