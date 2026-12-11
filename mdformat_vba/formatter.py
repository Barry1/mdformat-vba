import re

INDENT = "    "


def _normalize(line: str) -> str:
    result = re.sub(r"\s*=\s*", " = ", line)
    result = re.sub(r"\s+", " ", result)
    return result.strip()


def format_vba(code: str) -> str:
    indent = 0
    output: list[str] = []

    for line in code.splitlines():
        stripped = line.strip()
        lower = stripped.lower()

        if not stripped:
            output.append("")
            continue

        if lower.startswith(
            ("end if", "next", "loop", "end sub", "end function")
        ):
            indent = max(0, indent - 1)

        rendered = (
            stripped
            if stripped.startswith(("'", "#"))
            else _normalize(stripped)
        )
        output.append(f"{INDENT * indent}{rendered}")

        if (
            lower.startswith("if ") and lower.endswith(" then")
        ) or lower.startswith(("for ", "do", "sub ", "function ")):
            indent += 1

    return "\n".join(output) + "\n"
