import mdformat


def test_plugin_invoked() -> None:
    source = """
```vb
If x=1 Then
MsgBox x
End If
```
"""

    result = mdformat.text(source)

    assert "If x = 1 Then" in result
