def test_create_user_profile_success(client):
    response = client.post(
        "/profile",
        json={
            "education": "B.Tech CS",
            "experience": 2,
            "skills": ["Python", "SQL"],
            "interests": ["Data"],
            "goal": "Data Scientist"
        }
    )
    assert response.status_code == 200
    assert response.json()["status"] == "profile_created"


def test_create_user_profile_missing_skills(client):
    response = client.post(
        "/profile",
        json={
            "education": "B.Tech CS",
            "experience": 2,
            "interests": ["Data"],
            "goal": "Data Scientist"
        }
    )
    assert response.status_code == 400
    assert "skills" in response.json()["detail"]
