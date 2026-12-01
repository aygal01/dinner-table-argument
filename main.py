"""The Dinner Table Argument Line.

Prints one line that wins — or, more honestly, ends — a dinner-table
argument. The trick is older than the table itself: concede the point,
blame the cooling food, and declare a truce before anyone reloads.
"""

MAX_LENGTH = 150


def build_line() -> str:
    """Assemble the argument-ending line from its three beats."""
    beats = (
        "Fine, you're right and I'm wrong",
        "the potatoes are getting cold",
        "so let's eat before this becomes a second argument",
    )
    return ", ".join(beats) + "."


def shorten(line: str, limit: int) -> str:
    """Trim a line to `limit` chars without cutting mid-word."""
    if len(line) <= limit:
        return line
    cut = line[: limit - 3].rsplit(" ", 1)[0]
    return cut.rstrip(", ") + "..."


def main() -> None:
    print(shorten(build_line(), MAX_LENGTH))


if __name__ == "__main__":
    main()
