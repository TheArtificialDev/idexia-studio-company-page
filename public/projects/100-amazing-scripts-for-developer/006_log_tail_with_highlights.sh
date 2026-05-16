#!/bin/bash
tail -f "$1" | awk '
/ERROR/ {print "\x1b[31m" $0 "\x1b[0m"; next}
/WARN/  {print "\x1b[33m" $0 "\x1b[0m"; next}
/INFO/  {print "\x1b[32m" $0 "\x1b[0m"; next}
        {print $0}'
