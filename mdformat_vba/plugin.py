from .formatter import format_vba


def format_code(code: str, info: str) -> str:
    _ = info
    return format_vba(code)
