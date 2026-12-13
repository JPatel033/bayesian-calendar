# Personalized Bayesian Study Planner

A personalized study planning system that combines Bayesian inference, decision theory, and Google Calendar integration to recommend study actions based on a student's academic situation.

## 1. Project Overview

Students have different levels of understanding, face different concept difficulties, and experience different levels of stress when preparing for examinations. This project uses a Bayesian Network and decision theory to recommend an appropriate study action for each student's situation.

The system evaluates three possible actions:

- Rest
- Light study
- Intensive study

It estimates the probability of examination success for each action, calculates its expected utility, and recommends the action with the highest expected utility.

For non-rest recommendations, the system can also find an available time slot and create a study event in Google Calendar.

## 2. Project Status

**Overall status: Core project features implemented and tested.**

| Feature | Status |
|---|---|
| Bayesian Network with 10 variables | Complete |
| Modelling difficulty and mastery for three concepts | Complete |
| Handcrafted prior and conditional probability distributions | Complete |
| Probabilistic inference using Variable Elimination | Complete |
| Evaluation of three study actions | Complete |
| Expected utility calculation | Complete |
| Selection of the highest-utility action | Complete |
| Three student scenario simulations | Complete |
| Google Calendar OAuth authentication | Tested |
| Calendar event creation | Tested |
| Calendar scheduling conflict detection | Tested |
| Automated pytest suite | 6 tests passing |

### Known Limitations and Outstanding Issues

- Probability distributions are handcrafted assumptions rather than learned from historical student data.
- The model uses a simplified formula to estimate examination success.
- Only three academic concepts are represented.
- Stress is represented as a utility penalty rather than a separately modelled post-study outcome.
- The inference engine conditions on each candidate study action; it does not model a causal intervention or changes in mastery after studying.
- Calendar scheduling checks timed events from the primary calendar and retrieves up to 100 upcoming events.
- All-day calendar events are currently skipped.
- Calendar event retrieval does not implement pagination.
- Duplicate automatically generated study events are not prevented.
- Study durations and scheduling hours are currently fixed.

No known failing automated tests remain in the latest recorded test run. The limitations above are known areas for future improvement rather than reported test failures.

## 3. Technologies Used

- Python 3.14
- pgmpy 1.1.2
- NumPy
- Google Calendar API
- Google OAuth 2.0
- pytest

## 4. Bayesian Network Design

The Bayesian Network contains exactly 10 variables and 9 directed edges.

| Variable | Possible States |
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

The eight student-context variables and the candidate StudyAction variable influence ExamSuccess.

The conditional probability distribution for ExamSuccess is handcrafted using assumptions about mastery, difficulty, time remaining, stress, and study effort.

The model evaluates the probability of examination success under each candidate study action.

## 5. Probabilistic Inference

The system uses pgmpy's built-in **Variable Elimination** algorithm.

For each candidate action, it calculates:

`P(ExamSuccess = Yes | Student Evidence, StudyAction)`

The evidence consists of:

- Difficulty of three academic concepts.
- Mastery of three academic concepts.
- Days remaining before the examination.
- Current stress level.

The inference engine evaluates Rest, Light study, and Intensive study separately.

Implementation: `bayesian_network/inference.py`

## 6. Decision-Making and Utility

The system selects an action using the following expected utility function:

**Expected Utility = 100 × P(Exam Success) − Stress Cost**

The base stress costs are:

| Action | Base Stress Cost |
|---|---:|
| Rest | 0 |
| Light | 8 |
| Intensive | 20 |

The stress cost is multiplied according to the student's current stress level:

| Current Stress | Multiplier |
|---|---:|
| Low | 1.0 |
| Medium | 1.25 |
| High | 1.5 |

The system calculates expected utility for all three actions and selects the action with the highest value.

Implementation: `bayesian_network/decision.py`

## 7. Student Scenarios and Results

Three predefined scenarios demonstrate how different student circumstances affect the recommendation.

Run the simulations using:

```bash
python -m simulations.scenarios
```

### Struggling Student

- High difficulty across all three concepts.
- Low or medium mastery.
- Urgent examination timeline.
- High stress.

Recommendation: **Rest**

### Well-Prepared Student

- Low difficulty across all three concepts.
- High mastery across all three concepts.
- Comfortable examination timeline.
- Low stress.

Recommendation: **Light study**

### Overwhelmed Student

- Mixed concept difficulty.
- Low or medium mastery.
- Examination approaching soon.
- High stress.

Recommendation: **Rest**

The exact input values for these scenarios are defined in `simulations/scenarios.py`. The program prints the success probability, stress cost, expected utility, and recommended action for each scenario.

These recommendations are outputs of the current handcrafted model and should not be interpreted as empirically validated academic advice.

## 8. Google Calendar Integration

The project integrates with Google Calendar through the Google Calendar API and OAuth 2.0.

For a Light or Intensive study recommendation, the scheduler:

1. Evaluates the student's evidence.
2. Selects the highest-utility action.
3. Determines the study session duration.
4. Authenticates with Google Calendar.
5. Retrieves upcoming calendar events.
6. Searches for an available time slot.
7. Checks for overlapping timed events.
8. Creates a study event if a suitable slot is available.

Current scheduling configuration:

| Setting | Value |
|---|---|
| Time zone | America/Vancouver |
| Search window | Next 7 days |
| Available hours | 9 AM–6 PM |
| Light study duration | 1 hour |
| Intensive study duration | 5 hours |
| Rest duration | 0 hours |

Rest recommendations do not create calendar events.

Implementation:
- `calendar_integration/google_calendar.py`
- `calendar_integration/scheduler.py`

## 9. Project File Structure

```text
bayesian-calendar/
│
├── bayesian_network/
│   ├── __init__.py
│   ├── network.py
│   ├── inference.py
│   └── decision.py
│
├── calendar_integration/
│   ├── __init__.py
│   ├── google_calendar.py
│   └── scheduler.py
│
├── simulations/
│   ├── __init__.py
│   └── scenarios.py
│
├── tests/
│   ├── test_network.py
│   └── test_decision.py
│
├── docs/
│   └── project_report.md
│
├── requirements.txt
├── README.md
└── .gitignore
```

### How the Files Implement the Project Features

| File | Responsibility |
|---|---|
| `bayesian_network/network.py` | Defines the 10-variable Bayesian Network, prior distributions, and handcrafted ExamSuccess CPD. |
| `bayesian_network/inference.py` | Uses Variable Elimination to calculate examination-success probabilities. |
| `bayesian_network/decision.py` | Calculates expected utility for each action and selects the best action. |
| `simulations/scenarios.py` | Defines and runs the struggling, well-prepared, and overwhelmed student scenarios. |
| `calendar_integration/google_calendar.py` | Handles Google OAuth authentication, retrieving events, and creating calendar events. |
| `calendar_integration/scheduler.py` | Evaluates the recommendation, searches for an available slot, detects timed-event conflicts, and schedules study sessions. |
| `tests/test_network.py` | Tests Bayesian Network structure, validity, and probability calculations. |
| `tests/test_decision.py` | Tests action evaluation, probability validity, and highest-utility action selection. |
| `docs/project_report.md` | Provides the detailed project design, methodology, results, testing, discussion, limitations, and conclusion. |
| `requirements.txt` | Lists the Python dependencies required to install the project. |
| `.gitignore` | Prevents local credentials, OAuth tokens, virtual environments, and generated files from being committed. |

## 10. Installation and Execution

### Requirements

- Python 3.14 or a compatible Python version.
- A Google account.
- Google Calendar API enabled in a Google Cloud project.
- OAuth 2.0 Desktop App credentials for Google Calendar integration.

### Clone the Repository

```bash
git clone https://github.com/JPatel033/bayesian-calendar.git
cd bayesian-calendar
```

### Create and Activate a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Configure Google Calendar

1. Enable the Google Calendar API in Google Cloud.
2. Configure an OAuth consent screen and add the intended Google account as a test user if the application is in testing mode.
3. Create OAuth credentials for a Desktop App.
4. Download the credentials file.
5. Place it in the project root and name it `credentials.json`.

The application generates `token.json` after successful authentication.

**Security:** Never commit `credentials.json` or `token.json` to GitHub. Both files are excluded through `.gitignore`.

### Run the Student Scenario Simulations

```bash
python -m simulations.scenarios
```

This runs the three predefined student scenarios and displays the predicted success probabilities, stress costs, expected utilities, and recommended actions.

### Run the Google Calendar Scheduler

```bash
python -m calendar_integration.scheduler
```

The scheduler uses the well-prepared student example defined at the bottom of `calendar_integration/scheduler.py`.

It may create a real event in the authenticated Google Calendar. Run it only when you intend to create a study event.

### Run Automated Tests

```bash
python -m pytest -q
```

## 11. Testing and Validation

The project uses pytest for automated testing.

The latest recorded automated test result was:

**6 passed, 1 warning.**

The warning was a pgmpy deprecation warning and did not cause a test failure.

### Automated Test Cases

| Test | Testing Criteria |
|---|---|
| `test_network_has_ten_variables` | Confirms the Bayesian Network contains exactly 10 variables. |
| `test_network_is_valid` | Confirms that the network and its CPDs pass pgmpy's model validation. |
| `test_success_probability_is_valid` | Confirms that a calculated success probability is between 0 and 1 for the supplied evidence and Light action. |
| `test_decision_evaluates_all_actions` | Confirms that Rest, Light, and Intensive are all evaluated. |
| `test_selected_action_has_highest_utility` | Confirms that the selected action has the maximum expected utility among the three actions. |
| `test_success_probabilities_are_valid` | Confirms that all three action success probabilities are between 0 and 1. |

### Test Data

The automated inference and decision tests use a student evidence profile defined directly in:

- `tests/test_network.py`
- `tests/test_decision.py`

The test profile uses mixed concept difficulty, mixed mastery, soon examination timing, and medium stress.

The three demonstration scenario datasets are defined in:

- `simulations/scenarios.py`

### Manual Integration Testing

Google Calendar integration was also tested manually.

The following operations were verified:

- Successful Google OAuth authentication.
- Retrieval of upcoming primary-calendar events.
- Creation of a study event.
- Detection of an occupied time slot.
- Selection of another available time slot when a conflict was detected.

The calendar tests used the authenticated Google account and its existing calendar events.

## 12. Limitations and Future Improvements

The current project has several limitations:

- The probability distributions are handcrafted assumptions rather than probabilities learned from historical student performance data.
- The model represents only three academic concepts.
- The scoring formula used to construct the ExamSuccess CPD is simplified.
- Stress is represented through a utility penalty rather than a separate post-study stress variable.
- The inference engine conditions on candidate actions instead of modelling causal interventions.
- The scheduler retrieves up to 100 upcoming events from the primary calendar and does not implement pagination.
- All-day events are skipped during conflict checking.
- Duplicate automatically generated study events are not prevented.
- Study durations and available scheduling hours are fixed.

Potential future improvements include:

- Learning CPDs from real student performance data.
- Modelling changes in mastery and stress after study sessions.
- Supporting additional academic concepts and student evidence.
- Allowing students to customize study durations and preferred hours.
- Supporting multiple calendars.
- Handling all-day events and calendar pagination.
- Preventing duplicate study events.
- Comparing predicted outcomes with actual examination results.

## 13. Project Report

The detailed project report is available at:

`docs/project_report.md`

It explains the problem definition, Bayesian Network design, probability assumptions, inference task, utility function, experimental scenarios, Google Calendar integration, testing, discussion, limitations, and future improvements.
