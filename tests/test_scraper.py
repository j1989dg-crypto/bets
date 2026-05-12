"""Unit tests for scraper_tool components."""
import pytest
from datetime import datetime, timezone
from scraper_tool import (
    parse_raw_score,
    parse_total,
    _normalise_date,
)


class TestScoreParser:
    """Test score parsing functions."""

    def test_parse_raw_score_simple(self):
        """Test parsing a simple three-set score."""
        sets_a, sets_b, total = parse_raw_score("11-8, 7-11, 11-9")
        assert sets_a == 2
        assert sets_b == 1
        assert total == 57.0

    def test_parse_raw_score_five_sets(self):
        """Test parsing a five-set match."""
        sets_a, sets_b, total = parse_raw_score("11-5 11-7 9-11 10-12 11-8")
        assert sets_a == 3
        assert sets_b == 2
        assert total == 103.0

    def test_parse_raw_score_colon_separator(self):
        """Test score with colon separator."""
        sets_a, sets_b, total = parse_raw_score("11:9, 11:7, 11:6")
        assert sets_a == 3
        assert sets_b == 0
        assert total == 63.0

    def test_parse_raw_score_invalid(self):
        """Test invalid score format."""
        sets_a, sets_b, total = parse_raw_score("invalid score")
        assert sets_a is None
        assert sets_b is None
        assert total is None

    def test_parse_total_from_string(self):
        """Test parsing total points from string."""
        assert parse_total("47.5") == 47.5
        assert parse_total("50") == 50.0

    def test_parse_total_from_number(self):
        """Test parsing total points from number."""
        assert parse_total(45) == 45.0
        assert parse_total(48.5) == 48.5

    def test_parse_total_from_score(self):
        """Test extracting total from raw score."""
        total = parse_total("11-9, 11-8, 10-12, 11-7")
        assert total == 89.0

    def test_parse_total_none(self):
        """Test parsing None returns None."""
        assert parse_total(None) is None


class TestDateNormalizer:
    """Test date normalization."""

    def test_normalise_date_iso_format(self):
        """Test ISO format date."""
        result = _normalise_date("2026-05-12")
        assert result == "2026-05-12"

    def test_normalise_date_uk_format(self):
        """Test UK date format (day-first)."""
        result = _normalise_date("12/05/2026")
        assert result == "2026-05-12"

    def test_normalise_date_us_format(self):
        """Test US date format."""
        result = _normalise_date("05/12/2026")
        # dateutil with dayfirst=True interprets as day/month/year
        assert result == "2026-12-05"

    def test_normalise_date_long_format(self):
        """Test long date format."""
        result = _normalise_date("May 12, 2026")
        assert result == "2026-05-12"

    def test_normalise_date_empty_defaults_to_today(self):
        """Test empty string defaults to today."""
        result = _normalise_date("")
        today = datetime.today().strftime("%Y-%m-%d")
        assert result == today

    def test_normalise_date_whitespace_defaults_to_today(self):
        """Test whitespace defaults to today."""
        result = _normalise_date("   ")
        today = datetime.today().strftime("%Y-%m-%d")
        assert result == today


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
