
from bayesian_network.decision import evaluate_actions


def test_decision_evaluates_all_actions():
    evidence = {
        "Difficulty1": "high",
        "Difficulty2": "low",
        "Difficulty3": "high",
        "Mastery1": "medium",
        "Mastery2": "high",
        "Mastery3": "low",
        "DaysRemaining": "soon",
        "StressLevel": "medium",
    }

    result = evaluate_actions(evidence)

    assert set(result["results"]) == {
        "rest",
        "light",
        "intensive",
    }


def test_selected_action_has_highest_utility():
    evidence = {
        "Difficulty1": "high",
        "Difficulty2": "low",
        "Difficulty3": "high",
        "Mastery1": "medium",
        "Mastery2": "high",
        "Mastery3": "low",
        "DaysRemaining": "soon",
        "StressLevel": "medium",
    }

    result = evaluate_actions(evidence)

    utilities = [
        values["expected_utility"]
        for values in result["results"].values()
    ]

    assert result["expected_utility"] == max(utilities)


def test_success_probabilities_are_valid():
    evidence = {
        "Difficulty1": "high",
        "Difficulty2": "low",
        "Difficulty3": "high",
        "Mastery1": "medium",
        "Mastery2": "high",
        "Mastery3": "low",
        "DaysRemaining": "soon",
        "StressLevel": "medium",
    }

    result = evaluate_actions(evidence)

    for values in result["results"].values():
        assert 0 <= values["success_probability"] <= 1
