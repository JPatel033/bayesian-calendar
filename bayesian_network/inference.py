
from pgmpy.inference import VariableElimination

from bayesian_network.network import (
    model,
    ACTION_STATES,
    SUCCESS_STATES,
    DIFFICULTY_STATES,
    MASTERY_STATES,
    DAYS_STATES,
    STRESS_STATES,
)


# pgmpy's built-in exact inference algorithm.
inference = VariableElimination(model)


def probability_of_success(evidence, action):
    """
    Calculate P(ExamSuccess=yes | student evidence, StudyAction).

    evidence must contain the student's eight input variables.
    action must be rest, light, or intensive.
    """

    if action not in ACTION_STATES:
        raise ValueError(f"Invalid study action: {action}")

    expected_evidence = {
        "Difficulty1": DIFFICULTY_STATES,
        "Difficulty2": DIFFICULTY_STATES,
        "Difficulty3": DIFFICULTY_STATES,
        "Mastery1": MASTERY_STATES,
        "Mastery2": MASTERY_STATES,
        "Mastery3": MASTERY_STATES,
        "DaysRemaining": DAYS_STATES,
        "StressLevel": STRESS_STATES,
    }

    if set(evidence) != set(expected_evidence):
        missing = set(expected_evidence) - set(evidence)
        extra = set(evidence) - set(expected_evidence)
        raise ValueError(
            f"Evidence keys incorrect. Missing: {missing}; extra: {extra}"
        )

    for variable, allowed_states in expected_evidence.items():
        if evidence[variable] not in allowed_states:
            raise ValueError(
                f"Invalid state for {variable}: {evidence[variable]}"
            )

    observed_evidence = {
        **evidence,
        "StudyAction": action,
    }

    result = inference.query(
        variables=["ExamSuccess"],
        evidence=observed_evidence,
        show_progress=False,
    )

    states = result.state_names["ExamSuccess"]
    probabilities = result.values

    success_index = states.index("yes")

    return float(probabilities[success_index])
