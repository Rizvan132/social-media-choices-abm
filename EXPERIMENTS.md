
# Experimental Specification - Adoption Cascades and Potential Tipping Points

## 1. Research Question

Under what conditions do adoption cascades and potential tipping points emerge in sustainable purchasing behaviour within an online social network?

## 2. Experimental Objectives

The experiments aim to investigate:

- How social influence strength affects collective adoption.
- How initial adoption levels affect subsequent behavioural diffusion.
- Whether interactions between social influence and initial adoption generate large adoption cascades.
- Whether small changes in model parameters produce substantial changes in final adoption.
- How sensitive the observed outcomes are to alternative model configurations.

The experiments are exploratory and do not assume that a system-level tipping point necessarily exists.

## 3. Research Hypotheses

### H1 - Social Influence

Different strengths of social influence produce different collective adoption outcomes.

### H2 - Initial Adoption Conditions

Different initial adoption levels lead to differences in cascade magnitude beyond the initial adopters under otherwise identical model conditions.

### H3 - Interaction Effects

The relationship between social influence strength and collective adoption depends on the initial adoption level.

### H4 - Potential Tipping-Like Transitions

Under certain parameter configurations, small changes in social influence strength or initial adoption levels may produce substantial nonlinear changes in final adoption.

These hypotheses are informed by the theoretical and empirical literature documented in LITERATURE_REVIEW.md.

## 4. Experimental Variables

### Independent Variables

| Variable | Description |
|---|---|
| Social influence strength | Relative weight assigned to observed peer adoption |
| Initial adoption rate | Proportion of agents who are adopters before the simulation begins |

### Dependent Variables

| Variable | Description |
|---|---|
| Final adoption rate | Percentage of adopters at the end of the simulation |
| Cascade magnitude | Additional adoption beyond the initial adoption percentage |
| Adoption history | Adoption percentage at each simulation step |
| Maximum adoption increase | Largest percentage-point increase during a single simulation step |
| Stabilization time | First simulation step at which no additional agents adopt |
| Large cascade probability | Proportion of repeated simulations producing a predefined large cascade |

### Controlled Variables

The following variables remain constant during the primary experiment:

- Population size.
- Decision threshold.
- Network connectivity.
- Network topology.
- Sustainability preference distribution.
- Initial adopter selection strategy.
- Updating mechanism.
- Maximum simulation duration.

Selected controlled variables will subsequently be varied during sensitivity analysis.

## 5. Proposed Baseline Model Parameters

| Parameter | Python variable | Proposed baseline |
|---|---|---|
| Population size | num_users | 100 |
| Social influence strength | social_influence | 0.5 |
| Decision threshold | decision_threshold | 0.5 |
| Initial adoption rate | initial_adoption_rate | 0.20 |
| Followed users per agent | connections_per_user | 5 |
| Maximum simulation steps | simulation_steps | 100 |
| Initial adopter selection | seeding_strategy | preference |
| Random seed | seed | 42 |
| Sustainability preference distribution | sustainable_preference | Uniform between 0 and 1 |
| Network topology | - | Directed random network |
| Updating mechanism | - | Synchronous |
| Adoption reversibility | - | Irreversible |

The numerical parameter values are exploratory modelling assumptions rather than empirically calibrated estimates.

The proposed baseline differs from the original model, which uses a fixed initial preference threshold of 0.8 and runs for 20 simulation steps.

The proposed parameters must be implemented and verified before the main experiments are conducted.

## 6. Parameter Justification

| Parameter | Justification | Supporting literature |
|---|---|---|
| Population size of 100 | Simplified exploratory population suitable for initial experiments | Granovetter (1978); Centola (2010) |
| Social influence range of 0 to 1 | Represents the complete range from preference-driven to peer-driven decisions | Arce Salazar et al. (2013); Xu et al. (2026) |
| Decision threshold of 0.5 | Exploratory midpoint of the normalized decision score | Granovetter (1978); Watts (2002) |
| Variable initial adoption | Investigates the influence of initiating minorities | Watts (2002); Wiedermann et al. (2020) |
| Five followed users | Simplified representation of local social interactions | Watts (2002); Centola (2010) |
| Heterogeneous preferences | Represents differences between individual consumers | Granovetter (1978); Xu et al. (2026) |
| Repeated simulations | Examines variability across independently initialized systems | Watts (2002); Kaaronen and Strelkovskii (2020) |
| Synchronous updating | Ensures that adoption decisions use the same beginning-of-step information | Wiedermann et al. (2020) |
| Stabilization detection | Identifies when further adoption no longer occurs | Wiedermann et al. (2020) |
| Systematic parameter variation | Investigates nonlinear collective responses | Kaaronen and Strelkovskii (2020); Xu et al. (2026) |

The cited studies support the general modelling mechanisms and experimental approaches.

The specific numerical settings have been selected for this exploratory project and are not directly estimated from the cited studies.

## 7. Primary Experiment

### Social Influence Strength

Social influence strength will be varied from 0 to 1 in increments of 0.05.

This produces 21 parameter settings.

| Social influence | Interpretation |
|---|---|
| 0.00 | Personal preferences only |
| 0.25 | Relatively weak social influence |
| 0.50 | Equal weighting of personal preferences and peer behaviour |
| 0.75 | Relatively strong social influence |
| 1.00 | Peer behaviour only during subsequent adoption decisions |

The complete parameter sweep includes all intermediate values in increments of 0.05.

### Initial Adoption Conditions

Five initial adoption levels will be investigated.

| Scenario | Initial adoption rate | Initial adopters for N = 100 |
|---|---|---|
| A | 5% | 5 |
| B | 10% | 10 |
| C | 20% | 20 |
| D | 30% | 30 |
| E | 40% | 40 |

Under the primary initialization strategy, agents with the highest sustainability preferences will be selected as initial adopters.

The number of initial adopters will be calculated from the specified initial adoption rate and population size, rounded to the nearest whole agent.

### Experimental Combinations

Each social influence setting will be combined with each initial adoption setting.

Each parameter combination will be simulated using 30 different random seeds.

| Component | Number |
|---|---|
| Social influence settings | 21 |
| Initial adoption settings | 5 |
| Parameter combinations | 105 |
| Repetitions per combination | 30 |
| Total simulation runs | 3150 |

The same random seeds, ranging from 0 to 29, will be used across parameter combinations to facilitate matched comparisons.

For a given seed, agent preferences and network connections should remain identical when only social influence strength or initial adoption level is changed.

## 8. Control Scenario

The zero-social-influence setting serves as the control scenario.

When social influence equals zero, subsequent adoption decisions depend entirely on individual sustainability preferences.

The decision equation becomes:

D_i(t) = P_i

An agent adopts when:

P_i >= theta

The control scenario enables comparison between preference-driven adoption and adoption influenced by social interactions.

For each initial adoption setting, results should be compared with the corresponding zero-social-influence simulation using the same random seed.

The difference is calculated as:

Net social influence effect = Final adoption with social influence - Final adoption without social influence

This measure may be positive, negative, or zero.

Additional adoption beyond the initial adopters must not automatically be attributed to social influence because agents may also adopt based on personal preferences alone.

## 9. Sensitivity Analysis

Sensitivity analysis will examine whether the main experimental findings remain consistent under alternative model configurations.

| Parameter | Baseline | Alternative settings |
|---|---|---|
| Population size | 100 | 500, 1000 |
| Decision threshold | 0.5 | 0.4, 0.6 |
| Connections per agent | 5 | 2, 10 |
| Initial adopter selection | Preference-based | Random |
| Maximum simulation steps | 100 | Longer duration if stabilization is not reached |

Initially, one parameter will be changed at a time while the remaining parameters are held constant.

Sensitivity analysis may focus on selected parameter combinations and regions where substantial changes in adoption are observed.

For comparisons between preference-based and random initialization, the number of initial adopters must remain identical.

Random initialization should use a reproducible random ordering of agents.

Alternative network topologies and preference distributions may be investigated as optional extensions if time permits.

## 10. Outcome Measurements

### 10.1 Initial Adoption Rate

Initial adoption rate = Initial adopters / Total agents * 100

### 10.2 Final Adoption Rate

Final adoption rate = Final adopters / Total agents * 100

### 10.3 Cascade Magnitude

Cascade magnitude = Final adoption rate - Initial adoption rate

The result is expressed in percentage points.

This measure represents total additional adoption and does not independently establish a socially driven cascade.

### 10.4 Adoption Speed

Adoption speed at step t is calculated as:

Adoption increase(t) = Adoption rate(t) - Adoption rate(t - 1)

### 10.5 Maximum Adoption Increase

Maximum adoption increase = Maximum single-step adoption increase

This measure identifies the largest increase in collective adoption during a simulation.

### 10.6 Stabilization Time

Stabilization occurs when no additional agents adopt during a simulation step.

Because preferences, network connections, and parameters remain fixed, no subsequent adoption can occur after such a step under the current deterministic decision mechanism.

Stabilization time is recorded as the first step with no new adopters.

If the maximum simulation duration is reached before stabilization is confirmed, the run must be identified as not yet stabilized.

### 10.7 Large Cascade Probability

For exploratory analysis, a large adoption cascade is operationally defined as an increase of at least 30 percentage points beyond initial adoption.

Large cascade probability = Number of runs meeting the criterion / Total repeated runs

The 30-percentage-point criterion is a proposed analytical convention, not a universal definition obtained from the literature.

Its sensitivity should also be examined using alternative criteria, such as 20 and 40 percentage points.

## 11. Potential Tipping-Point Identification

Potential tipping-like transitions will be investigated through the relationship between control parameters and final adoption.

The analysis will examine:

- Mean final adoption across neighbouring parameter settings.
- Differences in final adoption using matched random seeds.
- Variability of outcomes across repeated simulations.
- Probability of large adoption cascades.
- Robustness under alternative population sizes and network connectivity.

As an initial screening criterion, an absolute change of at least 10 percentage points in mean final adoption between neighbouring social influence settings will be flagged for further investigation.

This criterion is exploratory and is not a formal mathematical definition of a tipping point.

Around candidate transitions, the social influence increment may be reduced from 0.05 to 0.01.

Initial adoption levels may also be investigated in finer increments around candidate transitions.

A candidate transition should be assessed against simulation variability, the zero-social-influence control, and sensitivity analysis results.

A rapid increase in adoption over simulation time does not alone establish a tipping point.

A sharp parameter-response curve does not independently establish a mathematical bifurcation.

The findings will therefore be described as potential tipping-like transitions unless stronger evidence supports a more definitive interpretation.

## 12. Statistical Analysis

For each parameter combination, the following descriptive statistics will be calculated:

- Number of simulations.
- Mean final adoption rate.
- Median final adoption rate.
- Standard deviation.
- Minimum and maximum values.
- Mean cascade magnitude.
- Mean maximum adoption increase.
- Stabilization frequency.
- Mean stabilization time among stabilized simulations.
- Probability of large adoption cascades.
- Mean net social influence effect relative to the matched control.

Individual simulation results will be retained to investigate variability and possible differences between outcome distributions.

The analysis will focus on descriptive statistics, parameter-response relationships, matched comparisons, and sensitivity analysis.

## 13. Visualization Requirements

The experimental results should be presented using the following visualizations.

| Visualization | Purpose |
|---|---|
| Adoption trajectory line graph | Show adoption development over simulation time |
| Parameter-response line graph | Compare final adoption across social influence settings |
| Heatmap | Show combined effects of social influence and initial adoption |
| Box plot | Compare variability across repeated simulations |
| Cascade probability graph | Show the frequency of large adoption cascades |
| Sensitivity analysis plots | Examine robustness under alternative model configurations |

Adoption trajectory graphs should include variability across repeated simulations where appropriate.

If simulations stop early after stabilization, their final adoption percentages should be carried forward to the common observation horizon when calculating average trajectories.

Parameter-response graphs and adoption-over-time graphs must be clearly distinguished.

## 14. Experimental Output Files

The experimental script should generate structured output files.

### simulation_results.csv

One row per individual simulation run.

Proposed columns:

- seed
- num_users
- social_influence
- initial_adoption_rate
- decision_threshold
- connections_per_user
- seeding_strategy
- simulation_steps
- initial_adoption
- final_adoption
- cascade_magnitude
- max_adoption_increase
- stabilized
- stabilization_time
- large_cascade

### adoption_history.csv

One row per simulation step for each simulation run.

Proposed columns:

- seed
- num_users
- social_influence
- initial_adoption_rate
- decision_threshold
- connections_per_user
- seeding_strategy
- simulation_steps
- step
- adoption_percentage

### summary_results.csv

Aggregated results for each parameter combination.

The file should contain descriptive statistics and the calculated outcome measures.

All adoption percentages in the output files will be expressed on a scale from 0 to 100.

The input parameter initial_adoption_rate will be expressed as a proportion from 0 to 1.

## 15. Reproducibility

To ensure reproducibility:

- Random seeds must be recorded.
- Parameter settings must be recorded for every simulation.
- The same seed should reproduce the same results under identical settings.
- Python dependencies must be documented.
- Source code must be maintained through GitHub.
- Model documentation must remain consistent with the implemented code.
- Raw simulation results must be retained.
- Changes to the experimental design must be documented.

The experimental procedures follow the general documentation and reproducibility principles discussed by Grimm et al. (2020).

## 16. Scientific Limitations

The model is designed for theoretical exploration rather than empirical prediction.

The numerical model parameters are not empirically calibrated.

The model assumes fixed sustainability preferences, irreversible adoption, and a simplified directed social network.

The model does not explicitly represent purchasing costs, product availability, income constraints, dynamic preferences, or repeated purchasing.

Potential tipping-like transitions may be influenced by discrete decision thresholds, network structure, initialization rules, and finite population effects.

The model cannot establish real-world tipping thresholds for sustainable purchasing behaviour.

## 17. Implementation Status

This document describes the proposed experimental specification.

The following mechanisms already exist in model.py:

- Adjustable population size.
- Adjustable social influence strength.
- Adjustable decision threshold.
- Adjustable simulation duration.
- Random seed control.
- Heterogeneous sustainability preferences.
- Directed random network formation.
- Synchronous adoption-state updating.
- Adoption history recording.

The following refinements are required before the complete experimental specification can be implemented:

- Adjustable initial adoption rate.
- Adjustable network connectivity.
- Preference-based and random initial adopter selection.
- Stabilization detection.
- Cascade magnitude calculation.
- Maximum adoption increase calculation.
- Additional structured simulation outputs.

The experimental script, model documentation, and visualization procedures must be aligned with the refined model before the main simulations are conducted.

## 18. References

The complete academic references and literature-based justification are provided in LITERATURE_REVIEW.md.

The model structure and individual submodels are documented in ODD.md.
