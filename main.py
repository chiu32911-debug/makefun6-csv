"""Report per line how many CSV fields it holds.

The scanner is taken to the letter: a double quote toggles the quoted
flag wherever it stands, except that a doubled double quote inside
quotes is one literal quote and leaves the flag on. A comma outside
quotes ends a field. The count is one more than the outside commas.
"""

import os
import re

MARK = re.compile(r'[",]')


def field_count(line: str) -> int:
    quoted = False
    commas = 0
    marks = list(MARK.finditer(line))
    index = 0
    while index < len(marks):
        mark = marks[index]
        if mark.group() == '"':
            following = marks[index + 1] if index + 1 < len(marks) else None
            if (
                quoted
                and following is not None
                and following.group() == '"'
                and following.start() == mark.start() + 1
            ):
                index += 2  # a doubled quote inside quotes: literal, flag stays
                continue
            quoted = not quoted
        elif not quoted:
            commas += 1
        index += 1
    return commas + 1


def main() -> None:
    input_name = next(name for name in os.listdir("/input") if name.endswith(".in"))
    with open("/input/" + input_name, "rb") as handle:
        text = handle.read().decode("utf-8")
    lines = text.split("\n")
    lines.pop()  # the piece after the final line feed is not a line
    answer = "".join(str(field_count(line)) + "\n" for line in lines)
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + input_name[:-3] + ".out", "w", encoding="utf-8") as handle:
        handle.write(answer)


if __name__ == "__main__":
    main()
