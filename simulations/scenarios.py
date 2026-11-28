
from bayesian_network.decision import evaluate_actions


SCENARIOS = {
    "Struggling student": {
        "Difficulty1": "high",
        "Difficulty2": "high",
        "Difficulty3": "high",
        "Mastery1": "low",
        "Mastery2": "low",
        "Mastery3": "medium",
        "DaysRemaining": "urgent",
        "StressLevel": "high",
    },

    "Well-prepared student": {
        "Difficulty1": "low",
        "Difficulty2": "low",
        "Difficulty3": "low",
        "Mastery1": "high",
        "Mastery2": "high",
        "Mastery3": "high",
        "DaysRemaining": "comfortable",
        "StressLevel": "low",
    },

    "Overwhelmed student": {
    "Difficulty1": "low",
    "Difficulty2": "high",
    "Difficulty3": "high",
    "Mastery1": "medium",
    "Mastery2": "low",
    "Mastery3": "medium",
    "DaysRemaining": "soon",
    "StressLevel": "high",
    },
}


def run_scenarios():
    for name, evidence in SCENARIOS.items():
        decision = evaluate_actions(evidence)

        print(f"\n{'=' * 45}")
        print(name)
        print("=" * 45)

        for action, values in decision["results"].items():
            probability = values["success_probability"] * 100

            print(
                f"{action.capitalize():10} | "
                f"Success: {probability:6.2f}% | "
                f"Stress cost: {values['stress_cost']:5.2f} | "
                f"Utility: {values['expected_utility']:6.2f}"
            )

        print(
            f"\nRecommended action: "
            f"{decision['action'].upper()}"
        )


if __name__ == "__main__":
    run_scenarios()
