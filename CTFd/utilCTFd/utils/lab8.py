def grade_label(score):
    """Return a label for a CTF score."""
    if score < 0:
        raise ValueError("score cannot be negative")
    if score >= 1000:
        return "expert"
    if score >= 500:
        return "advanced"
    if score >= 100:
        return "intermediate"
    return "beginner"
