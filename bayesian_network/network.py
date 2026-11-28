
from itertools import product

from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD


# --------------------------------------------------
# 1. Define the Bayesian network
# --------------------------------------------------

DIFFICULTY_STATES = ["low", "high"]
MASTERY_STATES = ["low", "medium", "high"]
DAYS_STATES = ["urgent", "soon", "comfortable"]
STRESS_STATES = ["low", "medium", "high"]
ACTION_STATES = ["rest", "light", "intensive"]
SUCCESS_STATES = ["no", "yes"]


DIFFICULTY_NODES = [
    "Difficulty1",
    "Difficulty2",
    "Difficulty3",
]

MASTERY_NODES = [
    "Mastery1",
    "Mastery2",
    "Mastery3",
]

INPUT_NODES = (
    DIFFICULTY_NODES
    + MASTERY_NODES
    + ["DaysRemaining", "StressLevel"]
)

ACTION_NODE = "StudyAction"
OUTCOME_NODE = "ExamSuccess"


# The outcome depends on all the input variables and the
# selected study action.
edges = [
    (node, OUTCOME_NODE)
    for node in INPUT_NODES + [ACTION_NODE]
]

model = DiscreteBayesianNetwork(edges)


# --------------------------------------------------
# 2. Define prior probability distributions
# --------------------------------------------------

cpds = []

for node in DIFFICULTY_NODES:
    cpds.append(
        TabularCPD(
            variable=node,
            variable_card=2,
            values=[[0.5], [0.5]],
            state_names={node: DIFFICULTY_STATES},
        )
    )

for node in MASTERY_NODES:
    cpds.append(
        TabularCPD(
            variable=node,
            variable_card=3,
            values=[[0.33], [0.34], [0.33]],
            state_names={node: MASTERY_STATES},
        )
    )

cpds.append(
    TabularCPD(
        variable="DaysRemaining",
        variable_card=3,
        values=[[0.33], [0.34], [0.33]],
        state_names={"DaysRemaining": DAYS_STATES},
    )
)

cpds.append(
    TabularCPD(
        variable="StressLevel",
        variable_card=3,
        values=[[0.33], [0.34], [0.33]],
        state_names={"StressLevel": STRESS_STATES},
    )
)

cpds.append(
    TabularCPD(
        variable=ACTION_NODE,
        variable_card=3,
        values=[[1 / 3], [1 / 3], [1 / 3]],
        state_names={ACTION_NODE: ACTION_STATES},
    )
)


# --------------------------------------------------
# 3. Define the ExamSuccess conditional probability table
# --------------------------------------------------

evidence_nodes = INPUT_NODES + [ACTION_NODE]

state_names = {
    "Difficulty1": DIFFICULTY_STATES,
    "Difficulty2": DIFFICULTY_STATES,
    "Difficulty3": DIFFICULTY_STATES,
    "Mastery1": MASTERY_STATES,
    "Mastery2": MASTERY_STATES,
    "Mastery3": MASTERY_STATES,
    "DaysRemaining": DAYS_STATES,
    "StressLevel": STRESS_STATES,
    "StudyAction": ACTION_STATES,
}

evidence_card = [
    len(state_names[node])
    for node in evidence_nodes
]

success_probabilities = []

# The order of combinations matches the evidence state order.
for combination in product(
    *(state_names[node] for node in evidence_nodes)
):
    values = dict(zip(evidence_nodes, combination))

    # Average mastery: low=0, medium=0.5, high=1.
    mastery_scores = {
        "low": 0.0,
        "medium": 0.5,
        "high": 1.0,
    }

    average_mastery = sum(
        mastery_scores[values[node]]
        for node in MASTERY_NODES
    ) / 3

    # Average difficulty: low=0, high=1.
    average_difficulty = sum(
        1.0 if values[node] == "high" else 0.0
        for node in DIFFICULTY_NODES
    ) / 3

    days_scores = {
        "urgent": 0.0,
        "soon": 0.5,
        "comfortable": 1.0,
    }

    stress_scores = {
        "low": 0.0,
        "medium": 0.5,
        "high": 1.0,
    }

    action_benefits = {
        "rest": 0.0,
        "light": 0.12,
        "intensive": 0.22,
    }

    # Handcrafted model assumptions.
    probability = (
        0.15
        + 0.45 * average_mastery
        - 0.20 * average_difficulty
        + 0.12 * days_scores[values["DaysRemaining"]]
        - 0.12 * stress_scores[values["StressLevel"]]
        + action_benefits[values["StudyAction"]]
    )

    # Keep probabilities within valid limits.
    probability = max(0.02, min(0.98, probability))

    success_probabilities.append(probability)


# Each column contains:
# P(ExamSuccess=no) and P(ExamSuccess=yes).
failure_probabilities = [
    1.0 - probability
    for probability in success_probabilities
]

cpds.append(
    TabularCPD(
        variable=OUTCOME_NODE,
        variable_card=2,
        values=[
            failure_probabilities,
            success_probabilities,
        ],
        evidence=evidence_nodes,
        evidence_card=evidence_card,
        state_names={
            **state_names,
            OUTCOME_NODE: SUCCESS_STATES,
        },
    )
)


# --------------------------------------------------
# 4. Add CPDs and validate the network
# --------------------------------------------------

model.add_cpds(*cpds)

if not model.check_model():
    raise ValueError("Bayesian network validation failed.")

print("Bayesian network created successfully.")
print(f"Number of variables: {len(model.nodes())}")
print(f"Number of edges: {len(model.edges())}")
