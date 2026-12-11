from mdformat_vba.formatter import format_vba


def test_if_block() -> None:
    source = """If x=1 Then
MsgBox x
End If
"""
    result = format_vba(source)

    assert "If x = 1 Then" in result
    assert "    MsgBox x" in result


def test_idempotent() -> None:
    source = """If x=1 Then
MsgBox x
End If
"""

    once = format_vba(source)
    twice = format_vba(once)

    assert once == twice
