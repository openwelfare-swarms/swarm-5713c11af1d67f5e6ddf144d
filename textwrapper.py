"""Small text-wrap helpers: wrap_words, indent_lines, dedent_lines."""


def wrap_words(text, width):
    """Greedily wrap words of text into lines no longer than width.

    A word longer than width stays whole on its own line.

    >>> wrap_words("the quick brown fox", 10)
    ['the quick', 'brown fox']
    >>> wrap_words("  a   b  ", 1)
    ['a', 'b']
    >>> wrap_words("tiny enormousword x", 5)
    ['tiny', 'enormousword', 'x']
    >>> wrap_words("", 5)
    []
    """
    lines = []
    line = ""
    for word in text.split():
        if line and len(line) + 1 + len(word) <= width:
            line += " " + word
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def dedent_lines(text):
    """Remove the longest common leading whitespace from non-blank lines.

    Whitespace-only lines become empty; line endings are kept.

    >>> dedent_lines("    a\\n      b\\n")
    'a\\n  b\\n'
    >>> dedent_lines("  x\\n   \\n  y")
    'x\\n\\ny'
    >>> dedent_lines("\\tq\\n\\t r\\n")
    'q\\n r\\n'
    >>> dedent_lines("no indent\\n  here\\n")
    'no indent\\n  here\\n'
    """
    lines = text.splitlines(keepends=True)
    margins = [line[:len(line) - len(line.lstrip())]
               for line in lines if line.strip()]
    margin = margins[0] if margins else ""
    for m in margins[1:]:
        i = 0
        while i < min(len(m), len(margin)) and m[i] == margin[i]:
            i += 1
        margin = margin[:i]
    out = []
    for line in lines:
        body = line.rstrip("\r\n")
        ending = line[len(body):]
        out.append((body[len(margin):] if body.strip() else "") + ending)
    return "".join(out)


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
