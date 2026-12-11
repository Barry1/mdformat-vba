import mdformat


def test_markdown_text_preserved() -> None:
    source = """# Title

Text before.

```vb
If x=1 Then
MsgBox x
End If
```

Text after.
"""

    result = mdformat.text(source)

    assert "# Title" in result
    assert "Text before." in result
    assert "Text after." in result
