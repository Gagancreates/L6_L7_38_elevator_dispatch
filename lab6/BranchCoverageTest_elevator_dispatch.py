"""Lab 6 - branch coverage tests for elevator_dispatch.py.

Goal: make every decision (if / for) evaluate both True and False,
including boundary values (630 kg limit, equal gaps, same floor).
"""
import pytest
from elevator_dispatch import next_direction, door_action, pick_elevator


# ---------- next_direction: every (direction x requests) combination ----------
@pytest.mark.parametrize(
    "current, direction, requests, expected",
    [
        # direction == "up"
        (3, "up", [5, 8], "up"),        # above present
        (3, "up", [1, 9], "up"),        # above and below -> keep going up
        (6, "up", [2], "down"),         # only below
        (4, "up", [], "idle"),          # nothing
        (4, "up", [4], "idle"),         # request on current floor only
        # direction == "down"
        (7, "down", [1, 3], "down"),    # below present
        (5, "down", [1, 9], "down"),    # above and below -> keep going down
        (2, "down", [9], "up"),         # only above
        (5, "down", [], "idle"),        # nothing
        (5, "down", [5], "idle"),       # request on current floor only
        # any other direction (idle / unknown)
        (1, "idle", [4], "up"),         # above
        (10, "idle", [2], "down"),      # below
        (3, "idle", [], "idle"),        # nothing
        (3, "idle", [3], "idle"),       # current floor only
        (5, "sideways", [1, 9], "up"),  # unknown direction prefers up
    ],
)
def test_next_direction_branches(current, direction, requests, expected):
    assert next_direction(current, direction, requests) == expected


# ---------- door_action: priority order and 630 kg boundary ----------
@pytest.mark.parametrize(
    "load, blocked, emergency, expected",
    [
        (100, False, True, "hold_open"),
        (900, True, True, "hold_open"),   # emergency beats overload/blocked
        (631, False, False, "overload"),  # just over the limit
        (700, True, False, "overload"),   # overload beats blocked
        (630, False, False, "close"),     # exactly at the limit is allowed
        (630, True, False, "reopen"),
        (0, True, False, "reopen"),
        (0, False, False, "close"),
    ],
)
def test_door_action_branches(load, blocked, emergency, expected):
    assert door_action(load, blocked, emergency) == expected


# ---------- pick_elevator: loop, idle penalty, tie-breaking ----------
def test_pick_no_cars_returns_none():
    # for-loop body never runs
    assert pick_elevator([], 3) is None


def test_pick_single_idle_car():
    assert pick_elevator([("A", 2, True)], 5) == "A"


def test_pick_single_busy_car():
    assert pick_elevator([("A", 2, False)], 5) == "A"


def test_pick_closer_idle_car_wins():
    cars = [("A", 10, True), ("B", 4, True)]
    assert pick_elevator(cars, 5) == "B"       # later car replaces best


def test_pick_first_car_kept_when_later_is_farther():
    cars = [("A", 5, True), ("B", 9, True)]
    assert pick_elevator(cars, 5) == "A"       # later car does not replace


def test_busy_penalty_makes_farther_idle_car_win():
    cars = [("Busy", 5, False), ("Idle", 8, True)]   # gaps 5 vs 3
    assert pick_elevator(cars, 5) == "Idle"


def test_tie_keeps_first_car():
    cars = [("A", 3, True), ("B", 7, True)]   # both gap 2
    assert pick_elevator(cars, 5) == "A"


def test_busy_car_on_floor_vs_idle_car_far_away():
    cars = [("Busy", 5, False), ("Idle", 20, True)]  # gaps 5 vs 15
    assert pick_elevator(cars, 5) == "Busy"
