from utils.utm import normalize_utm


def test_normalize_utm_none():
    """Test None input."""
    assert normalize_utm(None) is None


def test_normalize_utm_empty():
    """Test empty string input."""
    assert normalize_utm("") is None
    assert normalize_utm("   ") is None


def test_normalize_utm_case_insensitive():
    """Test case insensitive normalization."""
    assert normalize_utm("TEST") == "test"
    assert normalize_utm("Test") == "test"
    assert normalize_utm("tEsT") == "test"


def test_normalize_utm_strip_whitespace():
    """Test whitespace stripping."""
    assert normalize_utm("  test  ") == "test"
    assert normalize_utm("\ttest\n") == "test"
    assert normalize_utm("   ") is None


def test_normalize_utm_max_length():
    """Test maximum length truncation."""
    # Exact max length
    assert normalize_utm("a" * 100) == "a" * 100

    # Longer than max length
    assert normalize_utm("a" * 101) == "a" * 100
    assert normalize_utm("a" * 200) == "a" * 100

    # Shorter than max length
    assert normalize_utm("test") == "test"


def test_normalize_utm_special_characters():
    """Test special character handling."""
    assert normalize_utm("test-with-dashes") == "test-with-dashes"
    assert normalize_utm("test_with_underscores") == "test_with_underscores"
    assert normalize_utm("test.with.dots") == "test.with.dots"
    assert normalize_utm("test with spaces") == "test with spaces"
