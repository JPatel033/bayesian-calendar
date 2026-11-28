
from bayesian_network.inference import probability_of_success


# Additional stress burden associated with each action.
BASE_STRESS_COST = {
    "rest": 0,
    "light": 8,
    "intensive": 20,
}

# Existing stress makes demanding study sessions more costly.
STRESS_MULTIPLIER = {
    "low": 1.0,
    "medium": 1.25,
    "high": 1.5,
}


def evaluate_actions(evidence):
    """
    Calculate expected utility for every available action.
    Return the action with the highest expected utility.
    """

    results = {}

    for action, base_cost in BASE_STRESS_COST.items():
        probability = probability_of_success(evidence, action)

        stress_cost = (
            base_cost * STRESS_MULTIPLIER[evidence["StressLevel"]]
        )

        expected_utility = (100 * probability) - stress_cost

        results[action] = {
            "success_probability": probability,
            "stress_cost": stress_cost,
            "expected_utility": expected_utility,
        }

    best_action = max(
        results,
        key=lambda action: results[action]["expected_utility"],
    )

    return {
        "action": best_action,
        "expected_utility": results[best_action]["expected_utility"],
        "results": results,
    }
