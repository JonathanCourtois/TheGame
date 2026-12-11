import builtins
from src.utils.display import ask_int, strip_ansi, ctxt, Colors

def test_strip_ansi():
    assert strip_ansi(ctxt("hello", Colors.RED)) == "hello"

def test_ask_int_valid(monkeypatch):
    monkeypatch.setattr(builtins, "input", lambda prompt="": "3")
    assert ask_int("?", 0, 5) == 3

def test_ask_int_retries_until_valid(monkeypatch):
    answers = iter(["abc", "-1", "99", "4"])
    monkeypatch.setattr(builtins, "input", lambda prompt="": next(answers))
    assert ask_int("?", 0, 5) == 4
