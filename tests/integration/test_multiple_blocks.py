import mdformat


def test_only_vba_block_changes() -> None:
    source = """```python
x=1+2
```

```vb
If x=1 Then
MsgBox x
End If
```"""

    result = mdformat.text(source)

    assert "x=1+2" in result
    assert "If x = 1 Then" in result
