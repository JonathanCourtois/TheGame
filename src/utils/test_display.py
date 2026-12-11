import builtins
from src.utils.display import ask_int, ctxt, Colors, fside, visible_width

def test_ctxt_markup():
    assert ctxt("hello", Colors.RED) == "[red]hello[/]"

def test_visible_width_ignores_markup():
    assert visible_width(ctxt("hello", Colors.RED)) == 5

def test_fside_left():
    assert fside("ab", side='left', width=5) == "ab   "

def test_fside_right():
    assert fside("ab", side='right', width=5) == "   ab"

def test_ask_int_valid(monkeypatch):
    monkeypatch.setattr(builtins, "input", lambda prompt="": "3")
    assert ask_int("?", 0, 5) == 3

def test_ask_int_retries_until_valid(monkeypatch):
    answers = iter(["abc", "-1", "99", "4"])
    monkeypatch.setattr(builtins, "input", lambda prompt="": next(answers))
    assert ask_int("?", 0, 5) == 4
