"""Tests for Python package layout and build artifacts."""

import zipfile
from pathlib import Path

import pytest

import keyhint


def test_installed_package_paths_exist():
    package_dir = Path(keyhint.__file__).parent
    assert (package_dir / "config" / "vim.toml").is_file()
    assert (package_dir / "resources" / "window.ui").is_file()


def test_wheel_contains_cheatsheets_and_resources():
    dist_dir = Path(__file__).parent.parent / "dist"
    wheels = list(dist_dir.glob("keyhint-*.whl"))
    if not wheels:
        pytest.skip("No wheel in dist/; run uv build before this test")

    with zipfile.ZipFile(wheels[0]) as wheel:
        names = wheel.namelist()
        assert any(name.endswith("config/vim.toml") for name in names)
        assert any(name.endswith("resources/window.ui") for name in names)
