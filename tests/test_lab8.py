import pytest

from CTFd.utils.lab8 import grade_label, rank_teams, team_summary


def test_grade_label():
    assert grade_label(0) == "beginner"
    assert grade_label(100) == "intermediate"
    assert grade_label(500) == "advanced"
    assert grade_label(1000) == "expert"
    with pytest.raises(ValueError):
        grade_label(-1)


def test_team_summary():
    assert team_summary([]) == {"total": 0, "average": 0, "best": 0, "worst": 0}
    result = team_summary([300, 100, 500])
    assert result == {"total": 900, "average": 300, "best": 500, "worst": 100}
    with pytest.raises(ValueError):
        team_summary([100, -5])


def test_rank_teams():
    teams = [{"name": "a", "score": 200}, {"name": "b", "score": 1200}]
    ranked = rank_teams(teams)
    assert ranked[0]["name"] == "b"
    assert ranked[0]["rank"] == 1
    assert ranked[0]["label"] == "expert"
    assert ranked[1]["rank"] == 2
    assert ranked[1]["label"] == "intermediate"
