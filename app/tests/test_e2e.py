def test_full_career_flow(client):
    # Step 1: Create profile
    profile_res = client.post(
        "/profile",
        json={
            "education": "B.Tech CS",
            "experience": 1,
            "skills": ["Python"],
            "interests": ["AI"],
            "goal": "ML Engineer"
        }
    )
    assert profile_res.status_code == 200

    # Step 2: Skill gap analysis
    skill_res = client.post(
        "/skills/analyze",
        json={
            "skills": ["Python"],
            "target_role": "ML Engineer"
        }
    )
    assert skill_res.status_code == 200

    # Step 3: Career recommendation
    career_res = client.post(
        "/career/recommend",
        json={
            "skills": ["Python"],
            "interests": ["AI"]
        }
    )
    assert career_res.status_code == 200
