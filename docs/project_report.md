# Personalized Bayesian Study Planner
## COSC 329 Individual Project Report

## 1. Introduction

Students often struggle to determine how much time and effort they should dedicate to studying different concepts before an examination. A study plan that works for one student may not be suitable for another because students have different levels of understanding, face different concept difficulties, have varying amounts of time remaining, and experience different levels of stress.

The objective of this project is to develop a Personalized Bayesian Study Planner that uses probabilistic reasoning and decision theory to recommend an appropriate study action based on a student's current academic situation.

The system combines a handcrafted Bayesian Network, probabilistic inference, an expected utility function, and Google Calendar integration. It evaluates three possible actions: rest, light study, and intensive study. It selects the action with the highest expected utility and, when appropriate, schedules a study session in the student's Google Calendar.

## 2. Problem Definition and Objectives

The system addresses the following problem:

Given a student's concept difficulties, mastery levels, time remaining before an examination, and current stress level, determine which study action is expected to provide the best balance between examination success and stress.

The project has the following objectives:

- Represent the student's academic situation using a Bayesian Network.
- Model the difficulty and mastery of at least three concepts.
- Estimate examination success under different study actions.
- Use probabilistic inference to evaluate possible outcomes.
- Define a utility function that considers both examination success and stress.
- Select the action with the highest expected utility.
- Integrate the recommendation with Google Calendar to schedule study sessions.

## 3. Bayesian Network Design

### 3.1 Network Structure

The Bayesian Network contains 10 variables and 9 directed edges.

The eight student-context variables are:

- Difficulty1
- Difficulty2
- Difficulty3
- Mastery1
- Mastery2
- Mastery3
- DaysRemaining
- StressLevel

The ninth variable is StudyAction, representing the action being evaluated.

The final variable is ExamSuccess, representing whether the student is expected to pass the examination.

All nine input variables have directed edges into ExamSuccess.

The network therefore represents the assumption that examination success depends on concept difficulty, concept mastery, available preparation time, stress, and the selected study action.


### Bayesian Network Diagram

The following diagram shows the structure of the implemented Bayesian Network.

```mermaid
flowchart TB
    subgraph Concepts["Concept Difficulty and Mastery"]
        D1["Difficulty1"]
        D2["Difficulty2"]
        D3["Difficulty3"]
        M1["Mastery1"]
        M2["Mastery2"]
        M3["Mastery3"]
    end
    subgraph Context["Student Context"]
        DAYS["DaysRemaining"]
        STRESS["StressLevel"]
    end
    ACTION["StudyAction"]
    SUCCESS["ExamSuccess (No / Yes)"]
    D1 --> SUCCESS
    D2 --> SUCCESS
    D3 --> SUCCESS
    M1 --> SUCCESS
    M2 --> SUCCESS
    M3 --> SUCCESS
    DAYS --> SUCCESS
    STRESS --> SUCCESS
    ACTION --> SUCCESS
```

This network contains 10 variables and 9 directed edges. All nine input variables point to the ExamSuccess outcome variable.

### 3.2 Variable Definitions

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

The three difficulty variables and three mastery variables allow the system to represent individual differences across three academic concepts instead of treating the entire course as one subject.

### 3.3 Prior Probability Distributions

The initial prior distributions are handcrafted.

For each difficulty variable:

- P(Low) = 0.50
- P(High) = 0.50

For each mastery variable:

- P(Low) = 0.33
- P(Medium) = 0.34
- P(High) = 0.33

For DaysRemaining:

- P(Urgent) = 0.33
- P(Soon) = 0.34
- P(Comfortable) = 0.33

For StressLevel:

- P(Low) = 0.33
- P(Medium) = 0.34
- P(High) = 0.33

For StudyAction, all three actions have an equal prior probability of approximately 0.333.

These distributions provide neutral starting assumptions. In actual use, the system receives the student's current situation as evidence.

## 4. Conditional Probability Table Design

The conditional probability distribution for ExamSuccess is handcrafted using a scoring-based formula.

The model first converts categorical states into numerical scores.

### 4.1 Scoring Assumptions

Average mastery:

- Low = 0.0
- Medium = 0.5
- High = 1.0

Average difficulty:

- Low = 0.0
- High = 1.0

Days remaining:

- Urgent = 0.0
- Soon = 0.5
- Comfortable = 1.0

Stress level:

- Low = 0.0
- Medium = 0.5
- High = 1.0

Study action benefit:

- Rest = 0.00
- Light = 0.12
- Intensive = 0.22

### 4.2 Probability Formula

The probability of examination success is calculated as:

P(ExamSuccess = Yes) =

0.15 + 0.45 × AverageMastery
− 0.20 × AverageDifficulty
+ 0.12 × DaysScore
− 0.12 × StressScore
+ ActionBenefit

The resulting probability is restricted to the range 0.02 to 0.98 to avoid unrealistic certainty.

The probability of failure is calculated as:

P(ExamSuccess = No) = 1 − P(ExamSuccess = Yes)

### 4.3 Rationale for the Parameters

The parameters represent the following assumptions:

- Mastery has a positive influence on examination success because students who understand concepts are more likely to answer examination questions correctly.
- Difficulty has a negative influence because harder concepts require more effort and may reduce performance.
- More time remaining has a positive influence because students have additional opportunities to prepare.
- Higher stress has a negative influence because excessive stress may interfere with learning and examination performance.
- Intensive study has a larger immediate benefit than light study, while rest provides no additional study benefit.

The parameters are illustrative assumptions designed for this project. They are not learned from historical student performance data and should be calibrated using real data in future versions.

## 5. Probabilistic Inference

The project uses pgmpy's built-in Variable Elimination algorithm.

The inference task is to calculate:

P(ExamSuccess = Yes | Student Evidence, StudyAction)

The evidence consists of the student's eight context variables:

- Three concept difficulty values.
- Three concept mastery values.
- Days remaining.
- Current stress level.

The system evaluates the probability of success separately for each of the three possible actions.

Variable Elimination performs exact probabilistic inference using the network's conditional probability distributions.

The implementation is located in:

- `bayesian_network/network.py`
- `bayesian_network/inference.py`

## 6. Decision Theory and Utility Function

The system evaluates three possible actions:

1. Rest
2. Light study
3. Intensive study

The utility function balances examination success against the additional stress associated with each action.

Expected Utility = 100 × P(ExamSuccess = Yes) − Stress Cost

The base stress costs are:

| Action | Base Stress Cost |
|---|---:|
| Rest | 0 |
| Light | 8 |
| Intensive | 20 |

The stress cost is adjusted according to the student's current stress level.

| Current Stress | Multiplier |
|---|---:|
| Low | 1.0 |
| Medium | 1.25 |
| High | 1.5 |

Therefore:

Stress Cost = Base Stress Cost × Stress Multiplier

The system calculates expected utility for every action and recommends the action with the highest value.

This approach allows the system to consider both the potential academic benefit of studying and the additional burden associated with demanding study sessions.

The implementation is located in `bayesian_network/decision.py`.

## 7. Student Scenarios and Experimental Results

Three student scenarios were implemented to demonstrate how the system responds to different academic circumstances.

### 7.1 Struggling Student

Characteristics:

- High difficulty across all three concepts.
- Low mastery in two concepts and medium mastery in one.
- Urgent examination timeline.
- High stress.

Results:

| Action | Success Probability | Stress Cost | Expected Utility |
|---|---:|---:|---:|
| Rest | 2.00% | 0 | 2.00 |
| Light | 2.50% | 12 | -9.50 |
| Intensive | 12.50% | 30 | -17.50 |

Recommended action: Rest.

The model recommends rest because the additional stress cost of studying outweighs the predicted improvement in examination success under these assumptions.

### 7.2 Well-Prepared Student

Characteristics:

- Low difficulty across all three concepts.
- High mastery across all three concepts.
- Comfortable examination timeline.
- Low stress.

Results:

| Action | Success Probability | Stress Cost | Expected Utility |
|---|---:|---:|---:|
| Rest | 72.00% | 0 | 72.00 |
| Light | 84.00% | 8 | 76.00 |
| Intensive | 94.00% | 20 | 74.00 |

Recommended action: Light study.

Light study provides the highest expected utility because it improves the predicted examination success probability without introducing the larger stress cost associated with intensive study.

### 7.3 Overwhelmed Student

Characteristics:

- One concept has low difficulty and two have high difficulty.
- Mastery is medium, low, and medium across the three concepts.
- Examination timeline is soon.
- High stress.

Results:

| Action | Success Probability | Stress Cost | Expected Utility |
|---|---:|---:|---:|
| Rest | 10.67% | 0 | 10.67 |
| Light | 22.67% | 12 | 10.67 |
| Intensive | 32.67% | 30 | 2.67 |

Recommended action: Rest.

The result illustrates how the utility function penalizes demanding study actions when current stress is high.

### 7.4 Comparison of Scenarios

The scenarios demonstrate that the recommended action changes according to the student's evidence.

The well-prepared student receives a light-study recommendation, while the struggling and overwhelmed students receive rest recommendations.

These results demonstrate the interaction between probabilistic examination-success estimates and the stress-related utility penalty.

The recommendations are outcomes of the current handcrafted model, not empirically validated advice.

### 7.5 Discussion of Results

The results show how the recommended study action changes depending on a student's preparation, the difficulty of the course material, the time remaining before the exam, and the student's stress level. The three scenarios also demonstrate that the action with the highest probability of exam success is not necessarily the action with the highest expected utility.

For the well-prepared student, Light Study is recommended. Its exam success probability is 84%, compared with 72% for Rest and 94% for Intensive Study. Although Intensive Study has the highest success probability, its stress cost is also higher. After applying the utility function, Light Study receives an expected utility of 76, compared with 74 for Intensive Study and 72 for Rest. This shows how the model balances exam performance against the additional stress associated with studying.

The struggling student receives a Rest recommendation. Intensive Study increases the estimated exam success probability to 12.5%, compared with 2% for Rest. However, the stress penalty reduces the expected utility of Intensive Study to -17.5, while Rest has an expected utility of 2. This result shows that the current utility function places a significant penalty on intensive studying when a student's stress level is already high. It also shows a limitation of the model: recommending rest may not address the student's underlying difficulty with the course material.

The overwhelmed student also receives a Rest recommendation. In this scenario, Rest and Light Study both have an expected utility of approximately 10.67. The decision engine selects Rest because it appears first in the action evaluation order when the utilities are equal. Intensive Study has a higher estimated exam success probability of 32.67%, but its stress penalty reduces its expected utility to approximately 2.67. This scenario demonstrates that the utility function can favour a less demanding action even when another action has a higher predicted probability of success.

One important design decision in this project was to use handcrafted probability distributions and conditional probability values rather than training the network on a real student dataset. I selected the scoring assumptions and parameters to demonstrate how difficulty, mastery, time remaining, stress, and study actions can influence exam success. As a result, the numerical probabilities should be interpreted as estimates produced by the model, not as experimentally validated predictions of actual student performance.

The utility function also has a direct effect on the recommendations. Changing the stress penalties or the probability formula could produce different recommendations for the same student. This is an important trade-off in decision-making systems: the recommended action depends not only on predicted outcomes, but also on how those outcomes are valued.

Overall, the scenarios demonstrate that the Bayesian network performs probabilistic inference and that the decision engine compares all three available actions using expected utility. They also helped identify areas where the model could be improved, particularly by using real student data, testing different utility weights, and introducing more targeted study actions. I consider this project a working prototype of a personalized study-planning system rather than a validated tool for predicting real exam performance.

## 8. Google Calendar Integration

The system integrates with Google Calendar through the Google Calendar API and OAuth 2.0 authentication.

After evaluating the student's situation, the scheduler performs the following steps:

1. Evaluates all three study actions.
2. Identifies the action with the highest expected utility.
3. Determines the duration of the recommended session.
4. Authenticates with Google Calendar.
5. Retrieves upcoming calendar events.
6. Searches for an available study slot.
7. Checks for overlapping events.
8. Creates a calendar event if a suitable slot is available.

The current session durations are:

| Action | Duration |
|---|---:|
| Rest | 0 hours |
| Light | 1 hour |
| Intensive | 5 hours |

Rest does not create a calendar event.

The scheduler searches up to seven days ahead, between 9 AM and 6 PM, using the America/Vancouver time zone.

It checks for scheduling conflicts before inserting a study event.

The implementation is located in:
- `calendar_integration/google_calendar.py`
- `calendar_integration/scheduler.py`

The scheduler retrieves up to 100 upcoming events from the primary calendar. It checks timed events for overlapping intervals and skips all-day events. The implementation does not yet handle pagination or prevent duplicate automatically generated study events.

## 9. Testing and Validation

Automated tests were implemented using pytest.

The tests verify:

- The Bayesian Network contains 10 variables.
- The network contains the expected structure and valid conditional probability distributions.
- Probability calculations return valid values.
- All three study actions are evaluated.
- Expected utility values are calculated.
- The selected action has the highest expected utility.

The test suite completed successfully:

**6 tests passed.**

The Google Calendar integration was also tested through a successful authentication and event-creation process.

A scheduling-conflict test confirmed that the system detects an occupied calendar slot and selects another available time.

## 10. Limitations

The current implementation has several limitations.

First, the probability distributions are handcrafted assumptions rather than parameters learned from real student data. Consequently, predicted examination-success probabilities should not be interpreted as empirically calibrated probabilities.

Second, stress is represented through a utility penalty rather than a separate model of how stress changes after a study action.

Third, the model represents only three academic concepts and does not account for every factor that may affect examination performance.

Fourth, the scheduling system uses fixed study durations and a limited search window. It does not yet consider preferred study times, different session lengths, or all possible calendar constraints.

Finally, the current model uses a simplified scoring formula to generate the examination-success conditional probability table. More realistic relationships could be developed through student performance data or expert-informed probability estimates.

The scheduler does not currently account for all-day calendar events, and its event retrieval is limited to the first 100 upcoming events. It also does not prevent duplicate study events.

The inference engine conditions on each candidate study action rather than using a causal intervention. The current network does not model changes in concept mastery or stress after a study session.

## 11. Future Improvements

Potential improvements include:

- Learning conditional probabilities from real student performance data.
- Adding more academic concepts and student-specific evidence.
- Modelling how study actions affect future mastery.
- Introducing a separate variable for post-study stress.
- Supporting personalized study durations and preferred time windows.
- Improving calendar conflict detection and scheduling flexibility.
- Comparing predicted outcomes against actual examination performance.

## 12. Conclusion

This project demonstrates how Bayesian Networks and decision theory can be combined to support personalized study planning.

The Bayesian Network represents uncertainty in a student's academic situation and estimates examination success under different study actions. Variable Elimination is used to perform probabilistic inference, while an expected utility function balances examination success against stress costs.

The selected action is then connected to Google Calendar, allowing the system to find an available time and create a study event.

Although the current model relies on handcrafted assumptions and has several limitations, it provides a working demonstration of probabilistic reasoning, decision-making under uncertainty, and integration with an external calendar service.

The project also provides a foundation for future improvements using real student data and more advanced personalized scheduling techniques.

## 13. Project Repository and Video Presentation

GitHub Repository: https://github.com/JPatel033/bayesian-calendar

Video Presentation: https://drive.google.com/file/d/1hRkSJyVOEVpbAxexVJxBgMR7Jc44CJrB/view
