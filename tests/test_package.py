"""Smoke tests for the installable package."""

from importlib.metadata import metadata, version

from packaging.specifiers import SpecifierSet

import assetpulse

EXPECTED_PYTHON = SpecifierSet(">=3.12,<3.13")


def test_distribution_metadata_matches_public_package_version() -> None:
    """The importable package and installed distribution must describe one release."""
    distribution = metadata("assetpulse-ai")

    assert distribution["Name"] == "assetpulse-ai"
    assert SpecifierSet(distribution["Requires-Python"]) == EXPECTED_PYTHON
    assert assetpulse.__version__ == version("assetpulse-ai")


def test_python_requirement_comparison_ignores_order_and_whitespace() -> None:
    """Equivalent specifier clauses compare equally regardless of serialization."""
    equivalent_specifiers = (">=3.12,<3.13", "<3.13,>=3.12", "  <3.13 , >=3.12  ")

    assert all(SpecifierSet(specifier) == EXPECTED_PYTHON for specifier in equivalent_specifiers)


def test_public_api_is_deliberately_minimal() -> None:
    """Milestone 01 exposes metadata without prematurely defining domain APIs."""
    assert assetpulse.__all__ == ["__version__"]
