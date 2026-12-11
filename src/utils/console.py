# -*- coding: utf-8 -*-
"""
Central Rich console for The Game (roadmap Phase 3.5).

All terminal output should go through the `console` singleton defined here,
so colors, markup and layout stay consistent across the whole game.
"""
from rich.console import Console
from rich.theme import Theme

from src.utils.random_generator import Rarity

# One style per rarity: S magenta, A yellow, B blue, C green, D red
RARITY_STYLES = {
    Rarity.S: "bold magenta",
    Rarity.A: "bold yellow",
    Rarity.B: "bold blue",
    Rarity.C: "bold green",
    Rarity.D: "bold red",
}

THEME = Theme({
    **{f"rarity.{r.name}": style for r, style in RARITY_STYLES.items()},
    "gold": "yellow",
    "xp": "cyan",
    "life": "green",
    "life.low": "yellow",
    "life.critical": "red",
    "damage": "bold red",
    "debug": "dim orange3",
    "error": "bold red",
    "info": "cyan",
    "header": "bold white",
})

# Single console instance used everywhere (auto-detects terminal, colors, width)
console = Console(theme=THEME)


def rarity_style(rarity: Rarity) -> str:
    """Return the Rich style name for a rarity, e.g. 'rarity.S'."""
    return f"rarity.{rarity.name}"


def render_to_text(renderable, width: int = 120) -> str:
    """Render any Rich renderable to plain text (mainly used by the tests)."""
    recorder = Console(record=True, width=width, theme=THEME)
    recorder.print(renderable)
    return recorder.export_text()
