# Personalized Bayesian Study Planner

A personalized study planning system that combines Bayesian inference, decision theory, and Google Calendar integration to recommend study actions based on a student's academic situation.

## 1. Project Overview

The system models a student's learning situation using a Bayesian Network. It considers the difficulty of 3 concepts, mastery levels, days remaining before an exam, and current stress level.

Using probabilistic inference, the system estimates the probability of exam success under different study actions. It then applies an expected utility function to select the action that best balances exam performance and student stress.

The selected study action can be automatically scheduled in Google Calendar.

## 2. Technologies Used

- Python 3.14
- pgmpy
- NumPy
- Google Calendar API
- Google OAuth 2.0
- pytest

## 3. Bayesian Network

The network contains 10 variables:

| Variable | States |
|---|---|
| Difficulty1 | Low, High |
| Difficulty2 | Low, High |
| Difficulty3 | Low, High |
| Mastery1 | Low, Medium, High |
| Mastery2 | Low, Medium, High |
| Mastery3 | Low, Medium, High |
| DaysRemaining | Urgent, Soon, Comfortable |
| StressLevel | Low, Medium, High |
| StudyAction | Rest, Light, Intensive |
| ExamSuccess | No, Yes |

The eight student-context variables and the selected study action influence the ExamSuccess variable.

The conditional probability distribution for ExamSuccess is handcrafted using assumptions about mastery, difficulty, time remaining, stress, and study effort.

## 4. Probabilistic Inference

The system uses pgmpy's Variable Elimination algorithm to calculate the probability of exam success for each possible study action:

- Rest
- Light study
- Intensive study

The student's current circumstances are supplied as evidence to the Bayesian Network.

## 5. Decision-Making

The system evaluates each action using an expected utility function:

**Expected Utility = 100 × P(Exam Success) − Stress Cost**

The stress cost depends on the selected action and the student's current stress level.

The action with the highest expected utility is recommended.

## 6. Google Calendar Integration

The system authenticates with Google Calendar using OAuth 2.0.

For non-rest recommendations, it:

1. Retrieves upcoming calendar events.
2. Searches for an available study slot.
3. Checks for scheduling conflicts.
4. Creates a study event in the first available slot.

The scheduler searches up to seven days ahead, between 9 AM and 6 PM.

## 7. Project Structure

```text
bayesian-calendar/
├── bayesian_network/
│   ├── network.py
│   ├── inference.py
│   └── decision.py
├── calendar_integration/
│   ├── google_calendar.py
│   └── scheduler.py
├── simulations/
│   └── scenarios.py
├── tests/
│   ├── test_network.py
│   └── test_decision.py
├── docs/
├── requirements.txt
├── README.md
└── .gitignore
```

## 8. Installation and Execution

Clone the repository:

```bash
git clone https://github.com/JPatel033/bayesian-calendar.git
cd bayesian-calendar
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Configure Google Calendar OAuth credentials by placing your Google OAuth Desktop App credentials in the project root as `credentials.json`.

Run the Bayesian study planner:

```bash
python -m calendar_integration.scheduler
```

Run the automated tests:

```bash
python -m pytest -q
```

**Important:** Never commit `credentials.json` or `token.json` to GitHub.

## 9. Testing

The project includes automated tests for:

- Bayesian Network structure and validity.
- Probability calculations.
- Evaluation of available study actions.
- Expected utility calculations.
- Selection of the highest-utility action.

## 10. Limitations and Future Improvements

- The conditional probability distributions are handcrafted assumptions rather than probabilities learned from student data.
- Stress cost is represented using a simplified penalty rather than a separately modelled post-study stress variable.
- The system currently models three academic concepts.
- Future improvements could include learning probabilities from real student performance data, modelling changes in mastery over time, and improving scheduling based on individual study preferences.
