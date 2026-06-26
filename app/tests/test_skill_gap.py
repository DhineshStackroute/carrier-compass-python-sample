def test_skill_gap_analysis(client):
    response = client.post(
        "/skills/analyze",
        json={
            "skills": ["Python", "SQL"],
            "target_role": "Data Scientist"
        }
    )
    data = response.json()

    assert response.status_code == 200
    assert "strengths" in data
    assert "skill_gaps" in data
    assert "readiness_score" in data


def test_skill_gap_unknown_role(client):
    response = client.post(
        "/skills/analyze",
        json={
            "skills": ["Python"],
            "target_role": "AI Ninja"
        }
    )
    assert response.status_code == 404
