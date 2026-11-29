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


def team_summary(scores):
    """Return total, average, best and worst score for a team."""
    if not scores:
        return {"total": 0, "average": 0, "best": 0, "worst": 0}
    total = 0
    best = scores[0]
    worst = scores[0]
    for score in scores:
        if score < 0:
            raise ValueError("score cannot be negative")
        total += score
        if score > best:
            best = score
        if score < worst:
            worst = score
    average = total / len(scores)
    return {"total": total, "average": average, "best": best, "worst": worst}


def rank_teams(teams):
    """Sort teams by score, highest first, and add a rank."""
    ordered = sorted(teams, key=lambda team: team["score"], reverse=True)
    ranked = []
    position = 1
    for team in ordered:
        entry = dict(team)
        entry["rank"] = position
        entry["label"] = grade_label(team["score"])
        ranked.append(entry)
        position += 1
    return ranked
