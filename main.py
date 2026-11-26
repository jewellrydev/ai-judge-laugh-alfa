#!/usr/bin/env python3
"""Open-Door Policy — entry for Make the AI Judge Laugh (alfasurya91) on make.fun.

Prints exactly one line (under 200 characters): a joke about office life.
"""

LINE = "Our office has an open-door policy: every door is open except the one to the room where the decisions are made."


def main() -> None:
    assert "\n" not in LINE
    assert len(LINE) < 200
    print(LINE)


if __name__ == "__main__":
    main()
