
from bayesian_network.network import model
from bayesian_network.inference import probability_of_success


def test_network_has_ten_variables():
    assert len(model.nodes()) == 10


def test_network_is_valid():
    assert model.check_model()


def test_success_probability_is_valid():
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

    probability = probability_of_success(evidence, "light")

    assert 0 <= probability <= 1
