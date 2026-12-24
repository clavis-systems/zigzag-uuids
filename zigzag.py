"""Find UUIDs that were probably typed out and not drawn at random.

Write a UUID as 32 hex digits and count how many times it goes from a letter to a digit or back. There are 31 places
where that can happen. A random version 4 UUID changes about 14 times. I call it a zigzag when it changes 23 times or more:
a random one does that 23 times in 10,000, and this is computed, not estimated (run with --table).

    python zigzag.py FILE_OR_FOLDER ...      list the zigzags and the placeholders in your files
    python zigzag.py --table                 the exact chance of every number of changes
"""
import os
import re
import sys

THRESHOLD = 23
UUID = re.compile(r"(?<![0-9A-Fa-f])[0-9A-Fa-f]{8}-(?:[0-9A-Fa-f]{4}-){3}[0-9A-Fa-f]{12}(?![0-9A-Fa-f])")
PLACEHOLDER_PIECES = ("A1B2C3", "12345678", "23456789", "ABCDEF", "DEADBEEF")
NEXT = dict(zip("0123456789ABCDEF", "1234567890BCDEFA"))


def digits(uuid):
    return uuid.replace("-", "").upper()


def changes(uuid):
    """How many times the UUID goes from a letter to a digit or back (0 to 31)."""
    kind = [c in "ABCDEF" for c in digits(uuid)]
    return sum(a != b for a, b in zip(kind, kind[1:]))


def is_placeholder(uuid):
    """Obvious examples such as A1B2C3D4-..., 12345678-... or 00000000-.... They are counted apart."""
    h = digits(uuid)
    return any(p in h for p in PLACEHOLDER_PIECES) or re.search(r"(.)\1{5}", h) is not None or len(set(h)) < 6


def is_ladder(uuid):
    """Step sequences such as A7B8C9D0-E1F2-..., which a person can also type by hand."""
    h = digits(uuid)
    return sum(NEXT[h[i]] == h[i + 2] for i in range(30)) >= 8


def is_zigzag(uuid):
    return not is_placeholder(uuid) and changes(uuid) >= THRESHOLD


def background():
    """Exact chance of 0, 1, ... 31 changes in a random version 4 UUID.

    Digit 13 is always 4, digit 17 is 8, 9, A or B, and the other 30 are uniform (6 letters out of 16)."""
    state = {(None, 0): 1.0}
    for i in range(32):
        letter = 0.0 if i == 12 else 0.5 if i == 16 else 6 / 16
        new = {}
        for (last, n), p in state.items():
            for kind, q in ((True, letter), (False, 1 - letter)):
                if q:
                    key = (kind, n + (last is not None and last != kind))
                    new[key] = new.get(key, 0.0) + p * q
        state = new
    out = [0.0] * 32
    for (_, n), p in state.items():
        out[n] += p
    return out


def files(paths):
    for path in paths:
        if os.path.isfile(path):
            yield path
        for folder, inside, names in os.walk(path):
            inside[:] = [d for d in inside if d not in (".git", "node_modules", ".venv", "__pycache__")]
            for name in names:
                yield os.path.join(folder, name)


def scan(paths):
    seen = set()
    for path in files(paths):
        try:
            if os.path.getsize(path) > 5_000_000:
                continue
            with open(path, encoding="utf-8", errors="ignore") as f:
                for number, line in enumerate(f, 1):
                    for uuid in UUID.findall(line):
                        label = "placeholder" if is_placeholder(uuid) else "zigzag" if is_zigzag(uuid) else ""
                        if label:
                            print(f"{path}:{number}  {uuid}  {label}, {changes(uuid)} changes")
                        seen.add((uuid.upper(), label))
        except OSError:
            continue
    real = [label for _, label in seen if label != "placeholder"]
    print(f"{len(seen)} different UUIDs, {len(seen) - len(real)} placeholders, {real.count('zigzag')} zigzags; "
          f"by chance I would expect {len(real) * sum(background()[THRESHOLD:]):.2f} zigzags")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
    elif sys.argv[1] == "--table":
        p = background()
        for n in range(32):
            print(f"{n:2} changes  exactly {p[n]:.6f}  at least {sum(p[n:]):.6f}")
    else:
        scan(sys.argv[1:])
