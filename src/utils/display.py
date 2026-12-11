# -*- coding: utf-8 -*-
"""
Display helpers for The Game, built on Rich (roadmap Phase 3.5).

Colors are expressed as Rich markup: use `console.print(...)` for output,
`ctxt(text, Colors.RED)` to wrap a string in a style, and
`color_text_from_rarity(name, rarity)` for rarity-colored names.
"""
import sys
import select
import time
from platform import system

from src.utils.console import console, rarity_style
from src.utils.random_generator import Rarity

if system() == 'Windows':
    from msvcrt import getwch as getch
    from msvcrt import kbhit
else:
    def getch():
        return sys.stdin.read(1)

    def kbhit():
        results = select.select([sys.stdin], [], [], 0)
        return results[0] != []


class Colors:
    """Rich style names, to be used with ctxt() / console markup."""
    RED = "red"
    GREEN = "green"
    YELLOW = "yellow"
    ORANGE = "orange3"
    BLUE = "blue"
    MAGENTA = "magenta"
    CYAN = "cyan"
    BOLD = "bold"
    UNDERLINE = "underline"


def ctxt(text: str, color: str) -> str:
    """Wrap a text in a Rich markup style, e.g. ctxt('10', Colors.GREEN) -> '[green]10[/]'."""
    return f"[{color}]{text}[/]"


def dprint(text: str):
    """Print a debug message (dim orange)."""
    console.print(text, style="debug")


def color_text_from_rarity(name: str, rarity: Rarity) -> str:
    """Return the name wrapped in the markup style of its rarity."""
    return f"[{rarity_style(rarity)}]{name}[/]"


def visible_width(text: str) -> int:
    """Visible width (in terminal cells) of a possibly-markup string."""
    rendered = console.render_str(text)
    return max((len(line) for line in rendered.plain.splitlines()), default=0)


def fside(text: str, side: str = 'right', width: int = None) -> str:
    """Pad a (possibly markup) string to `width` cells, pushing it to `side`."""
    width = width if width is not None else console.size.width
    w = visible_width(text)
    if w >= width:
        return text
    pad = width - w
    if side == 'right':
        return ' ' * pad + text
    if side == 'left':
        return text + ' ' * pad
    left = pad // 2
    return ' ' * left + text + ' ' * (pad - left)


def timed_input(prompt, timeout=1):
    """Read a single key press within `timeout` seconds; returns None on timeout."""
    console.print(prompt, end='', markup=False)
    console.file.flush()
    start_time = time.time()
    input_str = ''
    while True:
        if kbhit():
            char = getch()
            if char == '\r':  # Enter key
                return input_str
            elif char == '\b':  # Backspace
                input_str = input_str[:-1]
            else:
                input_str += char
            return input_str
        if time.time() - start_time > timeout:
            return None


def ask_int(prompt, min_value=None, max_value=None):
    """
    Ask the user for an integer and re-ask until the input is a valid number
    within the optional [min_value, max_value] bounds.
    """
    while True:
        raw = console.input(prompt)
        try:
            value = int(raw)
        except ValueError:
            console.print("Invalid input. Please enter a number.", style="error")
            continue
        if min_value is not None and value < min_value:
            console.print(f"Value must be at least {min_value}.", style="error")
            continue
        if max_value is not None and value > max_value:
            console.print(f"Value must be at most {max_value}.", style="error")
            continue
        return value
