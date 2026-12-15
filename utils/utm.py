def normalize_utm(value: str | None, max_length: int = 100) -> str | None:
    """Normalize UTM parameter value.

    Args:
        value: The UTM parameter value to normalize
        max_length: Maximum length of the normalized value

    Returns:
        Normalized value or None if empty after normalization
    """
    if not value:
        return None

    # Strip whitespace and convert to lowercase
    normalized = value.strip().lower()

    # Truncate if longer than max_length
    if len(normalized) > max_length:
        normalized = normalized[:max_length]

    # Return None if empty after normalization
    return normalized if normalized else None
