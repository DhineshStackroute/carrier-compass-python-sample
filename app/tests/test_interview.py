def test_generate_interview_questions(client):
    response = client.post(
        "/interview/questions",
        json={
            "role": "Data Scientist",
            "level": "beginner"
        }
    )
    data = response.json()

    assert response.status_code == 200
    assert isinstance(data["questions"], list)
    assert len(data["questions"]) > 0


def test_interview_answer_evaluation(client):
    response = client.post(
        "/interview/evaluate",
        json={
            "question": "What is overfitting?",
            "answer": "Overfitting happens when a model learns noise instead of patterns."
        }
    )
    data = response.json()

    assert response.status_code == 200
    assert "feedback" in data
    assert "score" in data
