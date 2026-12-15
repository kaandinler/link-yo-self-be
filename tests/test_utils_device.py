from utils.device import classify_device


def test_classify_device_unknown():
    """Test unknown device classification."""
    assert classify_device(None) == "unknown"
    assert classify_device("") == "unknown"
    assert classify_device("   ") == "unknown"


def test_classify_device_bot():
    """Test bot device classification."""
    bots = ["googlebot", "bingbot", "slurp", "duckduckbot"]
    for bot in bots:
        assert classify_device(f"Mozilla/5.0 ({bot})") == "bot"
        assert classify_device(f"{bot} 1.0") == "bot"


def test_classify_device_tablet():
    """Test tablet device classification."""
    # iPad
    assert classify_device("Mozilla/5.0 (iPad; CPU OS 14_0 like Mac OS X)") == "tablet"
    assert classify_device("iPad") == "tablet"

    # Android tablet (without mobile)
    assert (
        classify_device("Mozilla/5.0 (Linux; Android 10; SM-T500) AppleWebKit/537.36")
        == "tablet"
    )
    assert classify_device("Android; Tablet") == "tablet"


def test_classify_device_mobile():
    """Test mobile device classification."""
    # iPhone
    assert (
        classify_device("Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X)")
        == "mobile"
    )
    assert classify_device("iPhone") == "mobile"

    # Android mobile
    assert (
        classify_device(
            "Mozilla/5.0 (Linux; Android 10; SM-A205U) AppleWebKit/537.36 Mobile"
        )
        == "mobile"
    )
    assert classify_device("Android Mobile") == "mobile"


def test_classify_device_desktop():
    """Test desktop device classification."""
    # Windows
    assert classify_device("Mozilla/5.0 (Windows NT 10.0; Win64; x64)") == "desktop"
    assert classify_device("Windows") == "desktop"

    # Mac
    assert (
        classify_device("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)") == "desktop"
    )
    assert classify_device("Mac") == "desktop"

    # Linux
    assert classify_device("Mozilla/5.0 (X11; Linux x86_64)") == "desktop"
    assert classify_device("Linux") == "desktop"


def test_classify_device_case_insensitive():
    """Test case insensitive classification."""
    assert classify_device("ANDROID MOBILE") == "mobile"
    assert classify_device("IPAD") == "tablet"
    assert classify_device("WINDOWS") == "desktop"
    assert classify_device("GOOGLEBOT") == "bot"
    assert classify_device("UNKNOWN") == "unknown"
