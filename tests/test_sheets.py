"""Tests for cheatsheet loading and matching."""

from pathlib import Path

import keyhint
from keyhint import sheets


def test_load_default_sheets():
    """Test loading of toml files shipped with package."""
    default_sheets = sheets.load_default_sheets()
    toml_files = (Path(__file__).parent.parent / "keyhint" / "config").glob("*.toml")

    assert len(default_sheets) == len(list(toml_files))


def test_get_sheet_id_by_active_window():
    sheet_list = [
        {
            "id": "vim",
            "match": {"regex_wmclass": "vim", "regex_title": ".*"},
        },
        {
            "id": "firefox",
            "match": {"regex_wmclass": "Firefox", "regex_title": ".*"},
        },
    ]

    assert sheets.get_sheet_id_by_active_window(
        sheet_list, wm_class="vim", window_title="file.txt"
    ) == "vim"
    assert sheets.get_sheet_id_by_active_window(
        sheet_list, wm_class="Firefox", window_title="GitHub"
    ) == "firefox"
    assert sheets.get_sheet_id_by_active_window(
        sheet_list, wm_class="Unknown", window_title=""
    ) is None


def test_package_includes_bundled_cheatsheets():
    config_dir = Path(keyhint.__file__).parent / "config"
    assert len(list(config_dir.glob("*.toml"))) >= 10
