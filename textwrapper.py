"""Small text-wrapping helpers."""


def indent_lines(text, prefix):
    """Add prefix to every line that is not whitespace-only; keep line endings.

    >>> indent_lines("a\\nb\\n", "> ")
    '> a\\n> b\\n'
    >>> indent_lines("a\\n\\n  \\nb", "  ")
    '  a\\n\\n  \\n  b'
    >>> indent_lines("x\\r\\ny", "-")
    '-x\\r\\n-y'
    >>> indent_lines("", "> ")
    ''
    """
    return "".join(
        prefix + line if line.strip() else line
        for line in text.splitlines(keepends=True)
    )
