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
