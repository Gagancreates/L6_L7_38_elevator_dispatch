"""Lab 6 - code (line) coverage tests for elevator_dispatch.py.

Goal: execute every line of elevator_dispatch.py at least once.
"""
from elevator_dispatch import next_direction, door_action, pick_elevator


# ---------- next_direction ----------
def test_up_with_requests_above_keeps_going_up():
    assert next_direction(3, "up", [5, 8]) == "up"


def test_up_with_only_requests_below_turns_down():
    assert next_direction(6, "up", [2]) == "down"


def test_up_with_no_requests_goes_idle():
    assert next_direction(4, "up", []) == "idle"


def test_down_with_requests_below_keeps_going_down():
    assert next_direction(7, "down", [1, 3]) == "down"


def test_down_with_only_requests_above_turns_up():
    assert next_direction(2, "down", [9]) == "up"


def test_down_with_no_requests_goes_idle():
    assert next_direction(5, "down", []) == "idle"


def test_idle_with_request_above_goes_up():
    assert next_direction(1, "idle", [4]) == "up"


def test_idle_with_request_below_goes_down():
    assert next_direction(10, "idle", [2]) == "down"


def test_idle_with_no_requests():
    assert next_direction(3, "idle", []) == "idle"


# ---------- door_action ----------
def test_emergency_holds_doors():
    assert door_action(100, False, True) == "hold_open"


def test_overload():
    assert door_action(700, False, False) == "overload"


def test_blocked_door_reopens():
    assert door_action(200, True, False) == "reopen"


def test_normal_close():
    assert door_action(200, False, False) == "close"


# ---------- pick_elevator ----------
def test_pick_single_busy_car():
    assert pick_elevator([("A", 2, False)], 5) == "A"
