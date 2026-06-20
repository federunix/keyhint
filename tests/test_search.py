"""Tests for cheatsheet and binding search filtering."""

from keyhint import search

SHEET_IDS = [
    "firefox",
    "firefox-tridactyl",
    "vim",
    "vscode",
    "vscode-copilot",
    "vscode-neovim",
]


def test_parse_search_text_single_cheatsheet_term():
    sheet_id, binding_terms = search.parse_search_text("vim", SHEET_IDS)
    assert sheet_id == "vim"
    assert binding_terms == []


def test_parse_search_text_cheatsheet_and_binding_terms():
    sheet_id, binding_terms = search.parse_search_text("vim copy", SHEET_IDS)
    assert sheet_id == "vim"
    assert binding_terms == ["copy"]


def test_parse_search_text_binding_only():
    sheet_id, binding_terms = search.parse_search_text("copy", SHEET_IDS)
    assert sheet_id is None
    assert binding_terms == ["copy"]


def test_parse_search_text_hyphenated_cheatsheet():
    sheet_id, binding_terms = search.parse_search_text("vscode copilot", SHEET_IDS)
    assert sheet_id == "vscode-copilot"
    assert binding_terms == []


def test_get_matching_sheet_ids_filters_dropdown():
    matches = search.get_matching_sheet_ids("fire", SHEET_IDS)
    assert matches == ["firefox", "firefox-tridactyl"]


def test_get_matching_sheet_ids_returns_all_when_empty():
    assert search.get_matching_sheet_ids("", SHEET_IDS) == SHEET_IDS


def test_get_matching_sheet_ids_with_binding_terms():
    matches = search.get_matching_sheet_ids("vim copy", SHEET_IDS)
    assert matches == ["vim"]


def test_pick_sheet_id_for_search_empty_text():
    assert search.pick_sheet_id_for_search("", SHEET_IDS, "firefox", "vim") == "firefox"


def test_pick_sheet_id_for_search_keeps_current_when_no_cheatsheet_match():
    assert search.pick_sheet_id_for_search("copy", SHEET_IDS, "firefox", "vim") == "vim"


def test_binding_matches_requires_all_terms():
    assert search.binding_matches(["copy"], "Yank (copy) / until end Verbs")
    assert not search.binding_matches(["copy", "paste"], "Yank (copy) / until end")


def test_binding_matches_empty_terms():
    assert search.binding_matches([], "any text")
