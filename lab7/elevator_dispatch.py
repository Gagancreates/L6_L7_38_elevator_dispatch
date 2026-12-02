import re

# A floor number: optional sign then ASCII digits only (basements are negative).
# re.ASCII stops int() from accepting Unicode digits such as '٣' or '1_000'.
_INT_RE = re.compile(r"[+-]?\d+", re.ASCII)
_MAX_DIGITS = 6        # no building has a million floors; also blocks huge-int DoS
_MAX_INPUT_LEN = 10_000


def _to_int(token):
    """Strictly convert a trimmed token to int, or return None."""
    token = token.strip()
    if not _INT_RE.fullmatch(token) or len(token.lstrip("+-")) > _MAX_DIGITS:
        return None
    return int(token)


def _valid_text(text):
    return isinstance(text, str) and 0 < len(text) <= _MAX_INPUT_LEN


def parse_request(text):
    """'5->9' -> (5, 9). Returns None for anything malformed."""
    if not _valid_text(text):
        return None
    parts = text.split('->')
    if len(parts) != 2:
        return None
    start, end = _to_int(parts[0]), _to_int(parts[1])
    if start is None or end is None:
        return None
    return start, end


def total_travel(floors_csv):
    """'1,5,3,9' -> 12. Returns None if any floor is missing or not an integer."""
    if not _valid_text(floors_csv):
        return None
    floors = [_to_int(f) for f in floors_csv.split(',')]
    if any(f is None for f in floors):
        return None
    return sum(abs(floors[i + 1] - floors[i]) for i in range(len(floors) - 1))


def load_percent(text):
    """'450 of 630' -> 71. Returns None for bad format, negative load or capacity <= 0."""
    if not _valid_text(text):
        return None
    parts = text.split(' of ')
    if len(parts) != 2:
        return None
    load, capacity = _to_int(parts[0]), _to_int(parts[1])
    if load is None or capacity is None or load < 0 or capacity <= 0:
        return None
    return load * 100 // capacity


def main():
    print("==== Running parse_request ====")
    user_input = input("Enter a request as FROM->TO (e.g. 5->9): ")
    result = parse_request(user_input)
    print("From and To:", result if result is not None else "Invalid request")

    print("\n==== Running total_travel ====")
    user_input = input("Enter floors visited as CSV (e.g. 1,5,3,9): ")
    result = total_travel(user_input)
    print("Floors Travelled:", result if result is not None else "Invalid floor list")

    print("\n==== Running load_percent ====")
    user_input = input("Enter load as 'X of Y' (e.g. 450 of 630): ")
    result = load_percent(user_input)
    print("Load Percent:", result if result is not None else "Invalid load")

if __name__ == "__main__":
    main()
