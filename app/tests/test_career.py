def test_career_recommendation(client):
    response = client.post(
        "/career/recommend",
        json={
            "skills": ["Python", "SQL"],
            "interests": ["Data", "Visualization"]
        }
    )
    data = response.json()

    assert response.status_code == 200
    assert isinstance(data["recommended_roles"], list)
    assert len(data["recommended_roles"]) > 0
    assert "fit_reason" in data["recommended_roles"][0]


def test_career_recommendation_no_data(client):
    response = client.post(
        "/career/recommend",
        json={
            "skills": [],
            "interests": []
        }
    )
    assert response.status_code == 400
