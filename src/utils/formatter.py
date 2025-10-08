
"""
Utility functions for formatting and escaping content for web display.

This module includes helpers such as HTML escaping for safe rendering in web environments.
"""


def escape_html(s: str) -> str:
    """
    Escapes special HTML characters in a string for safe web rendering.

    Parameters
    ----------
    s : str
        The input string to escape.

    Returns
    -------
    str
        The HTML-escaped version of the input string, with special characters converted to HTML entities.
    """
    return (
        s.replace("&", "&amp;")
         .replace("<", "&lt;")
         .replace(">", "&gt;")
         .replace("\n", "<br>")
    )
    
    
    