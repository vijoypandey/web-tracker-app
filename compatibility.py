"""
Compatibility module for Python 3.13+ compatibility
Handles the removal of the cgi module
"""

import sys
import urllib.parse

# Create a minimal cgi module replacement for Python 3.13+
class CgiModule:
    @staticmethod
    def parse_header(line):
        """Parse a Content-type like header."""
        parts = line.split(';')
        key = parts[0].strip().lower()
        pdict = {}
        for p in parts[1:]:
            if '=' in p:
                name, value = p.split('=', 1)
                pdict[name.strip()] = value.strip().strip('"')
        return key, pdict

# Monkey patch sys.modules to include our cgi replacement
if 'cgi' not in sys.modules:
    sys.modules['cgi'] = CgiModule()

# Also handle any other potential compatibility issues
try:
    import feedparser
except ImportError as e:
    if 'cgi' in str(e):
        # If feedparser fails due to cgi, our monkey patch should handle it
        import feedparser 