"""Tests for shortcut label formatting."""

from keyhint.binding import replace_keys, style_key


def test_replace_keys_direction_arrows():
    assert "↓" in replace_keys("Down")
    assert "↑" in replace_keys("Up")


def test_replace_keys_page_up():
    assert replace_keys("PageUp") == "Page ↑"


def test_style_key_keycap():
    key, classes = style_key("Ctrl")
    assert key == "Ctrl"
    assert classes == ["keycap"]


def test_style_key_divider():
    key, classes = style_key("+")
    assert key == "+"
    assert classes == ["dim-label"]
