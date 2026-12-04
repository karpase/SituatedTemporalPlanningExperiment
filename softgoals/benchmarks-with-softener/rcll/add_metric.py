import re
from pathlib import Path


def add_violation_metric(input_path, output_path=None):
    """Add a :metric minimizing the violations of all named preferences.

    Returns the new PDDL text, and also writes it to output_path if given.
    The text is unchanged if the file has no named preferences.
    """
    text = Path(input_path).read_text(encoding="utf-8")

    # Blank out comments, keeping the length so that positions still match.
    code = re.sub(r";[^\n]*", lambda m: " " * len(m.group()), text)

    if re.search(r"\(\s*:metric(?=[\s()])", code, re.IGNORECASE):
        raise ValueError(f"{input_path} already has a :metric")

    # (preference NAME ...). Unnamed ones, (preference (...)), don't match.
    found = re.findall(r"\(\s*preference\s+([^\s()]+)", code, re.IGNORECASE)

    # Remove duplicates (PDDL is case-insensitive), keeping first-seen order.
    unique = {}
    for name in found:
        unique.setdefault(name.lower(), name)

    if unique:
        terms = [f"(is-violated {name})" for name in unique.values()]
        # PDDL's + needs at least two operands.
        expr = terms[0] if len(terms) == 1 else f"(+ {' '.join(terms)})"

        last = code.rfind(")")
        if last == -1:
            raise ValueError(f"{input_path} has no closing parenthesis")

        text = (
            f"{text[:last].rstrip()}\n\n"
            f"  (:metric minimize {expr})\n"
            f"{text[last:]}"
        )

    if output_path is not None:
        Path(output_path).write_text(text, encoding="utf-8")

    return text


if __name__ == "__main__":
    import sys

    if len(sys.argv) not in (2, 3):
        sys.exit("usage: python add_metric.py INPUT.pddl [OUTPUT.pddl]")

    result = add_violation_metric(*sys.argv[1:])
    if len(sys.argv) == 2:
        print(result, end="")