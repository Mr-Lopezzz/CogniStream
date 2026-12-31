# CogniStream — Analytical Methodology

## 1. Introduction

CogniStream analyzes simulated developer activity records to generate indicators related to developer activity, potential flow state, context switching, and cognitive load.

The methodology uses activity events, timestamps, durations, and activity categories to calculate analytical metrics.

The indicators are experimental proxies and should not be interpreted as validated measurements of actual mental states or productivity.

## 2. Dataset Overview

The project uses simulated developer activity data containing:

- 600 activity records
- 5 developer IDs
- 120 records per developer
- 6 original data columns

The dataset includes:

| Column | Description |
|---|---|
| developer_id | Unique developer identifier |
| timestamp | Activity event timestamp |
| event_type | Type of developer activity |
| duration_minutes | Duration of the activity |
| repository | Associated project repository |
| source | Origin of the activity event |

## 3. Data Validation and Cleaning

### Data Validation

The validation module examines the dataset structure and checks its contents.

It identifies:
- Total number of records
- Number of columns
- Column names
- Dataset completeness and quality

### Data Cleaning

The cleaning module prepares the dataset for analysis.

Operations include:
- Timestamp parsing
- Removal of records with missing critical values
- Duplicate record removal
- Sorting records by developer and timestamp

The cleaned dataset is stored in:

`data/processed/developer_activity_clean.csv`

## 4. Developer Activity Metrics

The activity metrics module calculates developer-level activity statistics.

Key metrics include:

- Total events
- Coding events
- Coding minutes
- Activity category counts

These metrics provide an overview of the recorded developer activity.

## 5. Flow-State Detection

The flow-state detector identifies potential periods of sustained coding activity.

The implemented detection rules include:

- Minimum flow block duration: 90 minutes
- Maximum idle gap: 10 minutes
- Consideration of interruption events such as Slack, meetings, code reviews, CI alerts, and breaks

The module identifies potential flow blocks based on the configured activity and timing rules.

Key outputs include:

- Number of potential flow blocks
- Total flow coding minutes
- Flow block rate

The flow block rate is calculated as:

`(Potential flow blocks / Total activity events) × 100`

These results represent patterns that may be consistent with sustained work, not proof of a developer's actual psychological flow state.

## 6. Context-Switch Analysis

Context switching represents transitions between different activity categories.

The context-switch analyzer examines consecutive activity records and identifies changes in activity type.

The analysis generates:

- Total context switches
- Developer-level context-switch counts
- Activity transition summaries

This helps identify patterns of fragmented activity and frequent transitions.

## 7. Cognitive Load Indicator

CogniStream calculates an experimental cognitive load indicator using three activity-based components:

1. Context-switch rate
2. Slack activity rate
3. Meeting activity rate

### 7.1 Component Rates

Context-switch rate:

`(Context switches / Total events) × 100`

Slack activity rate:

`(Slack events / Total events) × 100`

Meeting activity rate:

`(Meeting events / Total events) × 100`

### 7.2 Normalization

Each component is normalized against an internal reference value.

| Component | Reference Value |
|---|---:|
| Context-switch rate | 100 |
| Slack activity rate | 40 |
| Meeting activity rate | 20 |

Normalized values are capped at 100.

### 7.3 Weighted Indicator

The final indicator uses the following weighted formula:

`Cognitive Load Indicator = (Context × 0.50) + (Slack × 0.30) + (Meeting × 0.20)`

### 7.4 Load Categories

| Indicator Score | Category |
|---|---|
| 70 or above | High |
| 40 to below 70 | Moderate |
| Below 40 | Low |

The indicator reflects activity-pattern signals only. It does not measure actual cognitive effort, stress, mental health, or individual productivity.

## 8. Dashboard Data Integration

The dashboard data builder combines outputs from:

- Developer activity metrics
- Flow-state detection
- Context-switch analysis
- Cognitive load analysis

The results are joined using developer IDs.

Missing flow-block summary values are handled as zero where appropriate.

The consolidated dataset is saved as:

`data/reports/cognistream_dashboard_data.csv`

## 9. Analytical Results

The current simulated dataset produced the following observations:

| Metric | Result |
|---|---:|
| Total activity records | 600 |
| Number of developers | 5 |
| Total context switches | 431 |
| Potential flow blocks | 5 |

Developer-level cognitive load indicator results:

| Developer | Indicator | Category |
|---|---:|---|
| DEV004 | 71.67 | High |
| DEV002 | 71.24 | High |
| DEV005 | 65.42 | Moderate |
| DEV001 | 64.79 | Moderate |
| DEV003 | 61.25 | Moderate |

These results describe the generated sample dataset and are not generalizable to real software development teams.

## 10. Limitations

The methodology has several limitations:

- Activity records are simulated.
- Context switches are inferred from recorded event transitions.
- Flow-state detection relies on configured time and event rules.
- Cognitive load is estimated using activity-pattern proxies.
- The selected normalization references and weights are experimental.
- The indicators have not been clinically or scientifically validated.

The results should be used for technical demonstration and exploratory analysis, not employee evaluation or decisions about individual performance.

## 11. Future Methodological Improvements

Potential improvements include:

- Testing with real and appropriately consented activity data.
- Validating indicators against suitable research measures.
- Evaluating alternative normalization methods.
- Improving interruption and context-transition classification.
- Introducing configurable analysis thresholds.
- Comparing results across longer observation periods.

## 12. Conclusion

CogniStream combines activity metrics, transition analysis, rule-based flow-block detection, and a weighted cognitive load indicator into a unified developer analytics dataset.

The methodology demonstrates how structured event data can be transformed into exploratory insights through a modular Python analytics pipeline.