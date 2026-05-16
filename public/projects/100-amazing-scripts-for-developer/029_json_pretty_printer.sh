#!/bin/bash
# Usage: jp file.json   OR   curl ... | jp
if [ -n "$1" ]; then
    python3 -m json.tool "$1" | python3 -c "
import sys
data = sys.stdin.read()
try:
    import pygments, pygments.lexers, pygments.formatters
    lexer = pygments.lexers.JsonLexer()
    formatter = pygments.formatters.Terminal256Formatter()
    sys.stdout.write(pygments.highlight(data, lexer, formatter))
except ImportError:
    print(data)
"
else
    python3 -m json.tool | cat
fi
