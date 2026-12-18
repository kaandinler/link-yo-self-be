def classify_device(user_agent: str | None) -> str:
    """Classify user agent into device type.

    Returns:
        "mobile", "tablet", "desktop", "bot", "unknown"
    """
    if not user_agent:
        return "unknown"

    ua = user_agent.lower()

    # Bot detection
    if any(bot in ua for bot in ["googlebot", "bingbot", "slurp", "duckduckbot"]):
        return "bot"

    # Tablet detection (iPad, Android tablet without mobile)
    if "ipad" in ua:
        return "tablet"
    if "android" in ua and "mobile" not in ua:
        return "tablet"

    # Mobile detection
    if "iphone" in ua or "android" in ua and "mobile" in ua:
        return "mobile"

    # Desktop detection
    if any(desktop in ua for desktop in ["windows", "mac", "linux"]):
        return "desktop"

    return "unknown"
