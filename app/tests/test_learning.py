def test_learning_path_generation(client):
    response = client.post(
        "/learning/path",
        json={
            "skill_gaps": ["Statistics", "Machine Learning"],
            "target_role": "Data Scientist"
        }
    )
    data = response.json()

    assert response.status_code == 200
    assert isinstance(data["roadmap"], list)
    assert len(data["roadmap"]) > 0


def test_learning_path_no_gaps(client):
    response = client.post(
        "/learning/path",
        json={
            "skill_gaps": [],
            "target_role": "Data Scientist"
        }
    )
    assert response.status_code == 200
    assert response.json()["message"] == "No learning required"
