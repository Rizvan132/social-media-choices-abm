# ODD Protocol - Adoption Cascades and Potential Tipping Points in Sustainable Purchasing Behaviour

**Model version:** 2 (model implementation merged into `main` in commit `5294d43`).

**Implementation:** [`model.py`](model.py), `SocialMediaUser` and `run_simulation()`.

**Related documents:** [`EXPERIMENTS.md`](EXPERIMENTS.md) for experimental design and [`LITERATURE_REVIEW.md`](LITERATURE_REVIEW.md) for theoretical foundations and full references.

This specification follows the seven elements of the ODD (Overview, Design concepts, Details) protocol described by Grimm et al. (2020). It describes implemented Version 2 mechanisms; planned experimental analyses are identified separately.

## 1. Purpose and Patterns

### Purpose

The purpose of this agent-based model is to investigate the conditions under which sustainable purchasing behaviour spreads through an online social network and whether this diffusion can generate adoption cascades and potential system-level tipping points.

The model represents individual social media users with heterogeneous sustainability preferences who are connected through a simplified online social network. Agents observe the adoption behaviour of connected users and make adoption decisions based on a combination of personal preferences and social influence.

The study investigates how social influence strength and initial adoption conditions affect the diffusion of sustainable purchasing behaviour.

**Research question:** Under what conditions do adoption cascades and potential tipping points emerge in sustainable purchasing behaviour within an online social network?

The model is designed for theoretical exploration, not empirical prediction of purchasing behaviour. Its numerical parameter values are exploratory assumptions rather than calibrated estimates.

The model aims to identify conditions associated with limited diffusion, gradual adoption, and rapid adoption cascades. It also explores whether changes in model parameters produce abrupt transitions in collective adoption outcomes that could indicate potential tipping points.

### Patterns of Interest

The following patterns will be investigated:

Adoption over time: Changes in the proportion of agents who adopt sustainable purchasing behaviour throughout the simulation.

Cascade magnitude: The extent to which adoption spreads beyond the initial adopters.

Adoption speed: How quickly adoption increases across simulation steps.

Influence of initial conditions: Differences in adoption outcomes under different initial adoption levels.

Potential tipping points: Whether small changes in parameter values produce substantial and reproducible changes in collective adoption outcomes.

Version 2 records adoption over time, initial and final adoption percentages, cascade magnitude, maximum single-step adoption increase, stabilization indicators and large cascade classification.

The patterns are motivated by threshold-based collective behaviour and network cascades (Granovetter, 1978; Watts, 2002; Wiedermann et al., 2020), social influence on sustainable consumption (Arce Salazar et al., 2013; Xu et al., 2026), nonlinear sustainable behaviour dynamics (Kaaronen and Strelkovskii, 2020), and behavioural diffusion in online networks (Centola, 2010). These studies support the general mechanisms and patterns, not the specific numerical parameter settings.

Systematic parameter comparisons, matched controls and sensitivity analyses are specified in `EXPERIMENTS.md`. Additional adoption alone does not demonstrate a socially driven cascade.

The existence of a system-level tipping point is not assumed in advance and must be assessed through repeated simulation experiments.

## 2. Entities, State Variables and Scales

### Entities

The model consists of individual social media users (agents) connected through a simplified online social network.

Each agent represents a potential adopter of sustainable purchasing behaviour. Agents differ in their individual sustainability preferences and may influence one another through their network connections.

The social network is represented by directed connections between agents. Each agent follows a configurable number of distinct randomly selected other agents, five by default when enough other agents exist.

Each agent has the following attributes:

### Agent State Variables

| Variable | Description | Type |
|---|---|---|
| `user_id` | Unique identifier | Integer |
| `sustainable_preference` | Preference between 0 and 1 | Float |
| `adopted` | Whether the agent has adopted | Boolean |

The sustainability preference remains constant throughout a simulation, while adoption status can change from False to True.

Once an agent adopts, it remains an adopter for the rest of the simulation.

### Network Structure

Each agent follows `min(connections_per_user, num_users - 1)` randomly selected other agents through directed social connections. Self-connections and duplicate connections within an agent's list are excluded.

These connections represent users whose adoption behaviour the agent can observe.

The network is generated during initialization and remains fixed throughout the simulation.

### Global Model Parameters

The baseline model uses the following parameters:

| Parameter | Baseline value | Description |
|---|---|---|
| `num_users` | 100 | Total number of simulated users |
| `social_influence` | 0.5 | Weight assigned to peer adoption behaviour |
| `decision_threshold` | 0.5 | Minimum decision score required for adoption |
| `simulation_steps` | 100 | Maximum number of simulation rounds |
| `seed` | 42 | Pseudorandom initialization seed |
| `initial_adoption_rate` | 0.20 | Requested initial adopter fraction (0 to 1) |
| `connections_per_user` | 5 | Requested number of followed users per agent |
| `seeding_strategy` | `preference` | Initial adopter selection: `preference` or `random` |

The large cascade classification uses a fixed analytical threshold of 30 percentage points. It is not a configurable function argument in Version 2. Alternative classification thresholds can be applied to the returned cascade magnitudes during experimental analysis.

Social influence strength is a global parameter shared by all agents rather than an individual agent attribute.

All eight function parameters listed above are configurable. Social influence and the decision threshold are common to all agents; individual heterogeneity comes from their preferences and local network observations.

### Temporal and Spatial Scales

Time is represented by discrete simulation steps. Each step represents an opportunity for non-adopting users to observe their followed users and reconsider adopting sustainable purchasing behaviour.

The baseline configuration permits up to 100 steps and stops earlier if a step produces no new adopters. Step 0 represents initialization. Steps are abstract decision opportunities and are not calibrated to calendar time.

The model has no geographical space. Instead, interactions occur through a fixed online social network.

The network is an abstract representation of online relationships rather than an empirical social media platform.

## 3. Process Overview and Scheduling

The model operates in discrete time steps and follows a synchronous updating process. All agents evaluate their adoption decisions using the adoption states observed at the beginning of each simulation step.

### Initialization (Before Step 1)

Before the simulation begins:

1. Validate the numeric model parameters and initialize a local pseudorandom number generator using `seed`.
2. Create `num_users` agents with unique identifiers and adoption statuses initially set to `False`.
3. Assign each agent a sustainability preference using `rng.random()` (uniform on [0, 1)).
4. Connect each agent to `min(connections_per_user, num_users - 1)` randomly selected other agents, excluding itself and duplicate connections.
5. Calculate `num_initial_adopters = round(num_users * initial_adoption_rate)`.
6. Select the initial adopters according to `seeding_strategy`: rank by descending preference or shuffle a copy of the agent list. An invalid strategy is rejected.
7. Set the selected agents' adoption statuses to `True`.
8. Record the initial adoption percentage at simulation step 0. Set `stabilized = False` and `stabilization_time = None`.

### Processes Within Each Simulation Step

The following processes occur in sequence:

1. **Identify non-adopters:** Agents who have already adopted are excluded from further adoption decisions.

2. **Observe connected users:** Each non-adopter observes the current adoption status of its followed users.

3. **Calculate peer adoption:** The proportion of followed users who have adopted is calculated; it is set to zero when the agent follows nobody.

4. **Calculate decision score:** Each non-adopter combines its individual sustainability preference and the observed peer adoption proportion, weighted by the social influence parameter.

5. **Evaluate adoption threshold:** If the decision score is greater than or equal to the decision threshold, the agent is selected for adoption.

6. **Update adoption states:** After all agents have been evaluated, the selected agents change their adoption status to `True` simultaneously.

7. **Record adoption:** The total number of adopters is counted, converted into an adoption percentage and rounded to 10 decimal places.

8. **Check stabilization:** If there are no new adopters, record the current step as the stabilization time and terminate the loop. Otherwise, proceed to the next step if the maximum duration has not been reached.

### Scheduling

The model repeats these processes for at most `simulation_steps` rounds (100 by default), unless stabilization is confirmed earlier.

The order in which agents are evaluated does not affect adoption decisions within a step because adoption changes are applied only after all evaluations are completed.

An agent who adopts during a particular step can influence other agents only from the following step onward.

Adoption is irreversible. Agents do not leave the network, change preferences, or become non-adopters again.

### Simulation Termination

The simulation ends when either:

- A completed step produces no new adopters. The model sets `stabilized = True`, records `stabilization_time = step + 1` (the Python loop is zero-indexed), and exits the loop.
- The maximum number of simulation steps is reached without observing a step with no new adopters. The model retains `stabilized = False` and `stabilization_time = None`.

Because preferences, network connections and parameters remain fixed and decisions are deterministic after initialization, a step without new adopters is an absorbing state: further iterations would produce the same adoption status for every agent.

After termination, the model calculates cascade magnitude, maximum single-step adoption increase and large cascade classification. It returns nine outputs, described in Sections 4.11 and 7.6–7.8.

## 4. Design Concepts

### 4.1 Basic Principles

The model is based on the principles of social influence, behavioural diffusion, and threshold-based adoption. Its individual decision rule combines personal preference and peer adoption into a weighted score. Threshold models of collective behaviour (Granovetter, 1978; Watts, 2002; Wiedermann et al., 2020) motivate the general mechanism, while work on sustainable consumption and behaviour motivates its application (Arce Salazar et al., 2013; Kaaronen and Strelkovskii, 2020; Xu et al., 2026). The particular weighted score and its parameters are simplified modelling assumptions.

Individuals may adopt sustainable purchasing behaviour based on their personal sustainability preferences and the adoption behaviour of other users in their social network.

The model investigates how these individual-level decisions can generate collective adoption patterns, including possible adoption cascades.

### 4.2 Emergence

Collective adoption patterns emerge from the decisions and interactions of individual agents.

Although each agent follows a relatively simple decision rule, the interaction of many connected agents can produce different system-level outcomes, such as limited diffusion, gradual adoption, or rapid adoption cascades.

Potential tipping points will be investigated through systematic parameter variation and repeated simulations.

### 4.3 Adaptation

Agents follow a fixed adoption decision rule throughout the simulation.

Non-adopting agents evaluate their adoption decisions based on personal sustainability preferences and observed peer adoption.

Their adoption status may change from non-adopter to adopter when the decision threshold is reached.

However, agents do not adapt their preferences, decision rules, or network connections over time. Adoption is irreversible.

### 4.4 Objectives

Agents do not explicitly maximize utility, income, or environmental benefits.

Instead, each non-adopting agent follows a predefined decision rule combining individual sustainability preference and the adoption behaviour of followed users.

The decision rule determines whether the agent adopts sustainable purchasing behaviour.

### 4.5 Learning

The current model does not include an explicit learning mechanism.

Agents do not update their personal preferences, learn from past outcomes, or develop new decision rules.

Changes in adoption occur through repeated exposure to the adoption status of followed users.

### 4.6 Prediction

Agents do not predict future purchasing behaviour or anticipate future adoption outcomes.

Adoption decisions depend only on current individual preferences and the observed adoption status of followed users.

### 4.7 Sensing

Each non-adopting agent observes the adoption status of the users it follows.

The agent calculates the proportion of followed users who have already adopted sustainable purchasing behaviour.

Agents do not observe the entire network or the personal preferences of other agents.

### 4.8 Interaction

Agents interact indirectly through a fixed, directed social network.

Each agent follows a configurable number of randomly selected other agents, five by default. Connections are directed and may be non-reciprocal.

The adoption behaviour of followed users contributes to the decision score of a non-adopting agent.

An agent who adopts during one simulation step can influence its followers in subsequent steps.

### 4.9 Stochasticity

Randomness is involved in assigning individual sustainability preferences, generating social network connections and selecting initial adopters under the random seeding strategy.

Preferences are randomly drawn using Python's `rng.random()`, from a uniform distribution on [0, 1).

Network connections are randomly selected during initialization.

A random seed controls the initialization process and allows simulations to be reproduced.

Given the same parameter values, explicit random seed and compatible Python environment, the simulation is reproducible. Following initialization, the adoption process is deterministic.

For a fixed seed, population size and connectivity, preferences and network connections are generated before the seeding strategy is applied. Changing only social influence, initial adoption rate or seeding strategy therefore preserves the generated preferences and network. Increasing the initial adoption rate within the same strategy selects a larger prefix of the same ordering, producing nested initial adopter sets. Selected tests have confirmed these properties.

### 4.10 Collectives

The model does not explicitly define groups, organizations, or communities as separate entities.

However, collective adoption patterns may emerge from interactions between individual agents.

The overall adoption rate is calculated across the entire population.

### 4.11 Observation

The model records aggregate adoption outcomes at initialization and after each completed simulation step.

| Returned key | Description | Unit or type |
|---|---|---|
| `initial_adoption` | Adoption at step 0 | Percentage (0–100) |
| `final_adoption` | Adoption at termination | Percentage (0–100) |
| `adoption_history` | Adoption percentages from step 0 through termination | List of floats |
| `total_users` | Population size | Integer |
| `stabilized` | Whether a step without new adopters was observed | Boolean |
| `stabilization_time` | First completed step without new adopters | Integer or `None` |
| `cascade_magnitude` | Final adoption minus initial adoption | Percentage points |
| `max_adoption_increase` | Largest increase between consecutive recorded steps | Percentage points |
| `large_cascade` | Whether cascade magnitude is at least 30 percentage points | Boolean |

The history includes the final no-change step if stabilization is confirmed. The model does not pad trajectories after termination.

Additional analyses, such as large cascade probability across repeated runs, matched zero-social-influence comparisons, statistical summaries and detection of potential tipping-like transitions, belong to the experimental analysis. They are not calculated automatically by `run_simulation()`.

## 5. Initialization

### 5.1 Agent Creation

At the beginning of each simulation, the model creates a population of 100 social media users under the baseline configuration.

Each agent is assigned:
- A unique identification number (`user_id`) from 1 to `num_users` (1 to 100 by default).
- An individual sustainability preference (`sustainable_preference`).
- An initial adoption status (`adopted`), initially set to `False`.

### 5.2 Sustainability Preferences

Each agent receives a sustainability preference randomly generated using `rng.random()` from a uniform distribution on [0, 1).

This introduces heterogeneity into the population, meaning agents differ in their individual tendency to adopt sustainable purchasing behaviour.

Preferences remain constant throughout the simulation.

### 5.3 Social Network Initialization

Each agent is randomly connected to `min(connections_per_user, num_users - 1)` distinct other agents, five under baseline conditions.

Connections are directed, meaning an agent observes the adoption behaviour of the users it follows, but those users do not necessarily follow it back.

Self-connections and duplicate connections within an agent's list are excluded.

The network is generated once and remains unchanged throughout the simulation.

### 5.4 Initial Adoption

After preferences and network connections have been established, the model determines the number of initial adopters:

`num_initial_adopters = round(num_users * initial_adoption_rate)`

The requested initial adoption rate is a proportion between 0 and 1. Python's `round()` rounds to the nearest integer, using ties-to-even for exact halfway cases. The realized initial adoption percentage may differ slightly from the requested proportion in small populations.

Two selection strategies are implemented:

- **Preference-based (`preference`, default):** Sort the agents in descending order of sustainability preference and select the first `num_initial_adopters` agents. Ties retain the original agent ordering.
- **Random (`random`):** Copy the original agent list, shuffle that copy with the same pseudorandom number generator, and select the first `num_initial_adopters` agents. The original population list remains ordered by ID.

Selected agents are assigned an adoption status of `True`. All other agents remain non-adopters. The initial adopter count and percentage are recorded before the first social influence update.

For the baseline population of 100 and `initial_adoption_rate = 0.20`, both strategies select exactly 20 initial adopters. Their identities may differ.

### 5.5 Random Seed and Reproducibility

The model uses a pseudorandom number generator initialized with a specified random seed.

The baseline seed is 42.

Using the same explicit seed and model parameters in a compatible Python environment reproduces the same initial agent preferences, network connections, selected initial adopters and simulation outcomes. Preferences are generated first, network connections second, and any random seeding shuffle third.

Different seeds can be used in repeated experiments to investigate variability in adoption patterns.

### 5.6 Baseline Initial Conditions

| Component | Initial setting |
|---|---|
| Number of agents | 100 |
| Initial adoption status | `False` before assigning initial adopters |
| Sustainability preference | Uniform random distribution between 0 and 1 |
| Connections per agent | 5 |
| Network structure | Random, directed, and fixed |
| Initial adoption rate | 0.20 (20 agents at baseline) |
| Seeding strategy | Preference-based |
| Random seed | 42 |

These settings define the baseline simulation. Different initial adoption conditions and seeding strategies are now supported by the model; the complete planned experiments remain to be conducted.

## 6. Input Data

### 6.1 External Data

The current model does not use external empirical datasets as inputs.

No real social media user data, purchasing records, survey responses, or observed social network connections are imported into the simulation.

The model is exploratory and uses theoretically motivated assumptions to investigate behavioural diffusion.

### 6.2 Internally Generated Data

Agent sustainability preferences and social network connections are generated randomly during initialization.

Each agent receives a sustainability preference sampled using `rng.random()` from a uniform distribution on [0, 1).

Each agent is also assigned a configurable number of randomly selected followed users (five by default). Random seeding, when selected, uses an internally generated shuffled ordering.

These generated attributes determine the initial conditions and influence subsequent adoption decisions.

### 6.3 Parameter Inputs

The simulation uses the eight configurable inputs documented in Section 2.

| Parameter | Accepted values or implementation behaviour |
|---|---|
| `num_users` | Positive integer |
| `social_influence` | Numeric value between 0 and 1 inclusive |
| `decision_threshold` | Numeric value between 0 and 1 inclusive |
| `simulation_steps` | Positive integer |
| `seed` | Explicit integer recommended for reproducible experiments; passed to Python's `random.Random` |
| `initial_adoption_rate` | Numeric value between 0 and 1 inclusive |
| `connections_per_user` | Non-negative integer; actual connectivity is capped at `num_users - 1` |
| `seeding_strategy` | `preference` or `random` |

The model checks the numeric ranges and integer conditions before initialization and rejects unsupported seeding strategies during initial adopter selection. Selected invalid inputs were tested successfully. The seed is handled by Python's random number generator rather than by a separate custom validation rule. Validation is not exhaustive for every possible Python input type.

The parameter values used in the experiments are documented separately in `EXPERIMENTS.md`. Their general rationale is supported by the literature, but their numerical values are not estimated from empirical data.

### 6.4 Limitations of Input Data

Because the model does not use empirical consumer or social network data, its parameter values and agent characteristics are not calibrated to a specific population.

The simulation is intended to explore possible behavioural mechanisms and patterns rather than predict actual sustainable purchasing rates.

Future research could incorporate survey data, empirical social network structures, or observed purchasing behaviour to improve realism and validation.

## 7. Submodels

This section describes the individual mechanisms implemented in the agent-based model. The submodels are executed within the `run_simulation()` function in `model.py`.

The submodels below are conceptual components of one reusable function; they are not implemented as separate Python functions.

### 7.1 Social Network Formation

**Purpose:** Establish the connections through which agents observe other users' adoption behaviour.

**Inputs:**
- Population of agents (`num_users`).
- Requested number of followed users per agent (`connections_per_user`).
- Random seed (`seed`).

**Process:**

For each agent, the model creates a list of all other agents, excluding the agent itself.

Each agent follows `min(connections_per_user, num_users - 1)` distinct other agents, randomly selected without replacement using `rng.sample()`.

The baseline population of 100 agents has five followed users per agent. Requested connectivity can be zero or larger than the number of available other users; the actual count is capped at `num_users - 1`.

**Python implementation:** `simulation_connections`, `possible_friends`, and `rng.sample(possible_friends, min(connections_per_user, len(possible_friends)))`.

These connections represent the users whose adoption status the agent can observe.

The connections are directed: if Agent A follows Agent B, Agent B does not necessarily follow Agent A.

**Output:** A fixed social network represented by a dictionary linking each agent's ID to the IDs of its followed users.

The network is generated once and remains unchanged during the simulation.

### 7.2 Initial Adoption

**Purpose:** Determine which agents have already adopted sustainable purchasing behaviour before social influence updates begin.

**Inputs:**
- Population of agents (`simulation_users`).
- Individual sustainability preferences (`sustainable_preference`).
- Requested initial adoption rate (`initial_adoption_rate`).
- Selection strategy (`seeding_strategy`).
- Pseudorandom number generator initialized with `seed`.

**Process:**

1. Calculate the requested number of initial adopters as `round(num_users * initial_adoption_rate)`.
2. If the strategy is `preference`, sort the agents by descending sustainability preference.
3. If the strategy is `random`, copy and shuffle the original population list using `rng.shuffle()`.
4. Reject any other strategy with a `ValueError`.
5. Mark the first `num_initial_adopters` agents in the selected ordering as adopters.

**Python implementation:**

```python
num_initial_adopters = round(num_users * initial_adoption_rate)

if seeding_strategy == "preference":
    ranked_users = sorted(
        simulation_users,
        key=lambda user: user.sustainable_preference,
        reverse=True
    )
elif seeding_strategy == "random":
    ranked_users = simulation_users.copy()
    rng.shuffle(ranked_users)
else:
    raise ValueError("Invalid seeding strategy")

for user in ranked_users[:num_initial_adopters]:
    user.adopted = True
```

**Output:** Initial adoption statuses and the initial adoption percentage.

The number of initial adopters is determined by the requested proportion and population size, rather than by a fixed personal preference cutoff. The baseline uses preference-based seeding as an exploratory representation of early adopters; random seeding provides an alternative for sensitivity analysis.

### 7.3 Social Influence Calculation

**Purpose:** Measure the adoption behaviour observed by each non-adopting agent.

**Inputs:**
- The agent's followed users.
- Adoption status of those users.

**Process:**

For each non-adopter, the model counts how many followed users have already adopted sustainable purchasing behaviour.

The peer adoption proportion is calculated as:

`peer_adoption = adopted_friends / len(followed_users)` (when followed users exist).

If `F_i` denotes the set of users followed by agent `i` and `A_j(t)` is 1 for an adopter and 0 otherwise at the beginning of a step, then:

`S_i(t) = sum(A_j(t) for j in F_i) / len(F_i)`.

For an empty `F_i`, `S_i(t) = 0`.

For example, if three of five followed users have adopted:

`peer_adoption = 3 / 5 = 0.6`

The resulting value ranges from 0 to 1.

If an agent has no followed users, peer adoption is defined as 0.

**Output:** The peer adoption proportion for each non-adopting agent.

### 7.4 Adoption Decision

**Purpose:** Determine whether a non-adopting agent adopts sustainable purchasing behaviour.

**Inputs:**
- Individual sustainability preference (`P_i`).
- Peer adoption proportion (`S_i`).
- Social influence strength (`alpha`).
- Decision threshold (`theta`).

**Decision Rule:**

Each non-adopter calculates a decision score:

`D_i(t) = (1 - alpha) * P_i + alpha * S_i(t)`

Where:
- `D_i` = adoption decision score.
- `P_i` = individual sustainability preference.
- `S_i` = peer adoption proportion.
- `alpha` = social influence strength.

The baseline values are:
- `alpha = 0.5`
- `theta = 0.5`

The agent adopts if:

`D_i >= theta`

Otherwise, the agent remains a non-adopter.

When `alpha = 0`, subsequent decisions depend only on personal preference. When `alpha = 1`, subsequent decisions depend only on observed peer adoption. Initial adopters are selected separately by the initialization strategy.

For `0 < alpha < 1` (and also algebraically for `alpha = 1`), the adoption condition can be expressed as an effective peer threshold:

`S_i(t) >= (theta - (1 - alpha) * P_i) / alpha`

Thus agents with different preferences can have different effective peer thresholds despite sharing a common decision threshold. A threshold above 1 cannot be reached through peer adoption under those settings; a threshold at or below 0 is already satisfied. This is a mathematical interpretation of the implemented rule, not a separate mechanism or a calibrated individual threshold.

Increasing the social influence weight does not necessarily increase the decision score: the score decreases with increasing `alpha` when peer adoption is lower than personal preference.

**Example:**

Suppose:
- Personal preference = 0.4.
- Social influence strength = 0.5.
- Three of five followed users have adopted.

Then:

`D_i = (1 - 0.5) * 0.4 + 0.5 * 0.6`

`D_i = 0.2 + 0.3 = 0.5`

Because the decision score reaches the threshold of 0.5, the agent adopts.

**Output:** A decision indicating whether the agent should adopt during the current simulation step.

### 7.5 Adoption State Updating

**Purpose:** Apply adoption decisions consistently across the population.

**Inputs:**
- List of non-adopting agents who meet the adoption threshold.

**Process:**

During each simulation step, the model evaluates all non-adopting agents before changing their adoption statuses.

Agents who meet the threshold are temporarily stored in a list of new adopters.

After all decisions have been evaluated, the adoption status of every agent in this list is changed to `True`.

This produces synchronous updating.

New adopters can influence other agents only during subsequent simulation steps.

Once adopted, an agent remains an adopter for the rest of the simulation.

**Output:** Updated adoption statuses for the population.

**Python implementation:** `new_adopters` collects qualifying agents before their statuses are updated. Agents with `adopted = True` are skipped during subsequent decision evaluations.

### 7.6 Adoption Observation

**Purpose:** Measure the spread of sustainable purchasing behaviour across the network.

**Inputs:**
- Adoption status of every agent.
- Total number of agents (`num_users`).

**Process:**

At initialization and after each simulation step, the model counts the total number of adopters.

The adoption percentage is calculated as:

`adoption_rate = round((number_of_adopters / num_users) * 100, 10)`

The adoption percentage is stored in `adoption_history`. The first entry corresponds to step 0 and the final entry corresponds to the last completed step.

**Outputs:**
- `initial_adoption`: first entry of `adoption_history`.
- `final_adoption`: last entry of `adoption_history`.
- `adoption_history`: all recorded adoption percentages.
- `total_users`: the population size.

The history contains at most `simulation_steps + 1` entries. Early termination produces a shorter history, including the final no-change step if stabilization is confirmed.

Rounding is applied to recorded percentages and derived metrics, not to the adoption decision score.

### 7.7 Stabilization Detection

**Purpose:** End the simulation when further adoption cannot occur under the current model assumptions and distinguish confirmed stabilization from reaching the simulation limit.

**Inputs:**
- List of new adopters in the current step (`new_adopters`).
- Current simulation step.
- Maximum duration (`simulation_steps`).

**Process:**

Before the loop, `stabilized = False` and `stabilization_time = None`.

After synchronous updating and recording the adoption percentage, the model checks whether the list of new adopters is empty:

```python
if not new_adopters:
    stabilized = True
    stabilization_time = step + 1
    break
```

The Python loop uses zero-based indexing, so `step + 1` is the completed simulation step number.

With fixed preferences, fixed connections, constant parameters and deterministic decisions, unchanged adoption statuses imply that the following step would produce the same decisions.

If the maximum number of steps is reached without observing a no-change step, stabilization is not confirmed, even if the last step happens to produce the final possible adoption.

**Outputs:**
- `stabilized`: `True` if stabilization is confirmed; otherwise `False`.
- `stabilization_time`: first completed step without new adopters; otherwise `None`.

### 7.8 Cascade Magnitude, Adoption Speed and Large Cascade Classification

**Purpose:** Quantify additional adoption, the largest single-step increase, and whether a run meets the predefined large cascade criterion.

**Input:** Recorded adoption history.

**Cascade magnitude:**

`cascade_magnitude = round(adoption_history[-1] - adoption_history[0], 10)`

The unit is percentage points. It measures total additional adoption beyond the initial adopters, not exclusively socially induced adoption.

**Adoption speed:**

The increase between consecutive recorded percentages is:

`increase(t) = adoption_history[t] - adoption_history[t - 1]`

The maximum single-step increase is the largest of these differences, rounded to 10 decimal places. The implementation uses a default of zero if there are no differences.

```python
max_adoption_increase = round(
    max(
        (
            adoption_history[i] - adoption_history[i - 1]
            for i in range(1, len(adoption_history))
        ),
        default=0.0
    ),
    10
)
```

**Large cascade classification:**

`large_cascade = cascade_magnitude >= 30.0`

The 30-percentage-point criterion is an exploratory analytical convention defined in `EXPERIMENTS.md`, not a universal definition of a cascade or tipping point. The model uses a fixed threshold; the planned sensitivity analysis can classify the returned cascade magnitudes using alternative thresholds of 20 and 40 percentage points.

**Outputs:**
- `cascade_magnitude` (percentage points).
- `max_adoption_increase` (percentage points).
- `large_cascade` (Boolean).

### 7.9 Baseline Model Verification

The following baseline outputs were obtained in the selected verification tests and reproduced after merging Version 2 into `main`.

| Measurement | Baseline result |
|---|---|
| Population | 100 |
| Initial adoption | 20% |
| Final adoption | 66% |
| Cascade magnitude | 46 percentage points |
| Maximum adoption increase | 7 percentage points |
| Stabilized | `True` |
| Stabilization time | Step 14 |
| Large cascade | `True` |

The recorded adoption history is:

```text
[20.0, 24.0, 30.0, 36.0, 43.0, 48.0, 51.0, 53.0, 56.0, 58.0, 60.0, 61.0, 63.0, 66.0, 66.0]
```

Under the same seed and initial adoption conditions, the zero-social-influence control (`social_influence = 0`) produced 50% final adoption, a cascade magnitude of 30 percentage points and stabilization at step 2.

For this specific matched comparison, the difference in final adoption is 66 - 50 = 16 percentage points.

Selected tests also verified reproducibility, boundary initial adoption rates, non-decreasing baseline adoption, network connectivity constraints, initial adopter identities and nested selection, matched initialization, maximum-duration handling, invalid parameter settings, and large cascade threshold boundaries.

These are technical verification results for selected configurations, not evidence that the model is empirically valid. The full primary parameter grid and larger-population sensitivity analyses have not yet been executed.

### 7.10 Planned Analysis of Adoption Cascades and Potential Tipping Points

The experimental design is documented separately in [`EXPERIMENTS.md`](EXPERIMENTS.md). The model now supplies the individual-run outcomes required for this design.

The planned analysis will examine:

1. **Social influence:** Compare outcomes across social influence values from 0 to 1 in increments of 0.05.
2. **Initial adoption:** Compare the five specified starting proportions (0.05, 0.10, 0.20, 0.30 and 0.40).
3. **Repeated simulations:** Use 30 matched seeds (0–29) for each of the 105 combinations, giving 3,150 primary runs.
4. **Matched control:** Compare final adoption with the corresponding zero-social-influence run using the same initial adoption rate and seed. The net social influence effect may be positive, negative or zero.
5. **Cascade probability:** Calculate the proportion of repeated runs classified as large cascades.
6. **Potential tipping-like transitions:** Screen neighbouring social influence settings for an absolute change of at least 10 percentage points in mean final adoption, investigate candidate regions at finer increments, and examine variability and robustness.
7. **Sensitivity analysis:** Vary population size, decision threshold, network connectivity and seeding strategy as specified in the experimental design.

The numerical screening and classification thresholds are exploratory conventions. A large cascade can occur even when social influence is zero. A rapid increase over simulation time or a steep parameter-response curve is not, on its own, evidence of a mathematical bifurcation or a real-world tipping point.

The simulation uses a fixed random directed network, fixed preferences, a common decision rule and irreversible adoption. It does not represent actual purchasing transactions, prices, income, product availability, repeated purchases, dynamic preferences or platform recommendation algorithms. These assumptions can influence the collective adoption patterns and limit generalization.

The findings will therefore be interpreted as outcomes of a simplified theoretical model. Potential tipping-like transitions will be reported cautiously, and their existence is not assumed in advance.

### 7.11 Links to the Python Implementation

| Model component | Implementation in `model.py` |
|---|---|
| Agent definition | `SocialMediaUser` |
| Main simulation | `run_simulation()` |
| Population and preferences | `simulation_users`, `rng.random()` |
| Network formation | `simulation_connections`, `rng.sample()` |
| Initial adoption | `num_initial_adopters`, `ranked_users`, `seeding_strategy` |
| Peer observation | `followed_users`, `adopted_friends`, `peer_adoption` |
| Adoption decision | `decision_score`, `decision_threshold` |
| Synchronous updating | `new_adopters` |
| Adoption history | `adoption_history` |
| Stabilization | `stabilized`, `stabilization_time`, `break` |
| Cascade measures | `cascade_magnitude`, `max_adoption_increase`, `large_cascade` |
| Simulation output | Returned results dictionary |

Full academic references and the rationale for the model mechanisms are available in [`LITERATURE_REVIEW.md`](LITERATURE_REVIEW.md).
