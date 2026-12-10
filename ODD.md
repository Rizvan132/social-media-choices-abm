

# ODD Protocol - Adoption Cascades and Potential Tipping Points in Sustainable Purchasing Behaviour

## 1. Purpose and Patterns

### Purpose

The purpose of this agent-based model is to investigate the conditions under which sustainable purchasing behaviour spreads through an online social network and whether this diffusion can generate adoption cascades and potential system-level tipping points.

The model represents individual social media users with heterogeneous sustainability preferences who are connected through a simplified online social network. Agents observe the adoption behaviour of connected users and make adoption decisions based on a combination of personal preferences and social influence.

The study investigates how social influence strength and initial adoption conditions affect the diffusion of sustainable purchasing behaviour.

The model aims to identify conditions associated with limited diffusion, gradual adoption, and rapid adoption cascades. It also explores whether changes in model parameters produce abrupt transitions in collective adoption outcomes that could indicate potential tipping points.

### Patterns of Interest

The following patterns will be investigated:

Adoption over time: Changes in the proportion of agents who adopt sustainable purchasing behaviour throughout the simulation.

Cascade magnitude: The extent to which adoption spreads beyond the initial adopters.

Adoption speed: How quickly adoption increases across simulation steps.

Influence of initial conditions: Differences in adoption outcomes under different initial adoption levels.

Potential tipping points: Whether small changes in parameter values produce substantial and reproducible changes in collective adoption outcomes.

The current model records adoption rates over time and final adoption rates. Additional cascade measures and systematic parameter comparisons are planned for the experimental analysis.

The existence of a system-level tipping point is not assumed in advance and must be assessed through repeated simulation experiments.

## 2. Entities, State Variables and Scales

### Entities

The model consists of individual social media users (agents) connected through a simplified online social network.

Each agent represents a potential adopter of sustainable purchasing behaviour. Agents differ in their individual sustainability preferences and may influence one another through their network connections.

The social network is represented by directed connections between agents. Each agent follows five randomly selected other agents.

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

Each agent is connected to five randomly selected other agents through directed social connections.

These connections represent users whose adoption behaviour the agent can observe.

The network is generated during initialization and remains fixed throughout the simulation.

### Global Model Parameters

The baseline model uses the following parameters:

| Parameter | Baseline value | Description |
|---|---|---|
| `num_users` | 100 | Total number of simulated users |
| `social_influence` | 0.5 | Weight assigned to peer adoption behaviour |
| `decision_threshold` | 0.5 | Minimum decision score required for adoption |
| `simulation_steps` | 20 | Number of simulation rounds |
| `seed` | 42 | Ensures reproducible random initialization |
| Connections per agent | 5 | Number of randomly selected followed users |
| Initial adoption preference threshold | 0.8 | Minimum preference required for initial adoption |

Social influence strength is a global parameter shared by all agents rather than an individual agent attribute.

The number of connections per agent and initial adoption preference threshold are currently fixed in the implementation.

### Temporal and Spatial Scales

Time is represented by discrete simulation steps. Each step represents an opportunity for non-adopting users to observe their followed users and reconsider adopting sustainable purchasing behaviour.

The baseline simulation runs for 20 steps.

The model has no geographical space. Instead, interactions occur through a fixed online social network.

The network is an abstract representation of online relationships rather than an empirical social media platform.

## 3. Process Overview and Scheduling

The model operates in discrete time steps and follows a synchronous updating process. All agents evaluate their adoption decisions using the adoption states observed at the beginning of each simulation step.

### Initialization (Before Step 1)

Before the simulation begins:

1. Create 100 agents with unique identifiers.
2. Assign each agent a sustainability preference randomly drawn from a uniform distribution between 0 and 1.
3. Connect each agent to five randomly selected other agents, excluding itself and duplicate connections.
4. Set the initial adoption status to `True` for agents whose sustainability preference is at least 0.8.
5. Record the initial adoption percentage at simulation step 0.

### Processes Within Each Simulation Step

The following processes occur in sequence:

1. **Identify non-adopters:** Agents who have already adopted are excluded from further adoption decisions.

2. **Observe connected users:** Each non-adopter observes the current adoption status of its five followed users.

3. **Calculate peer adoption:** The proportion of followed users who have adopted is calculated.

4. **Calculate decision score:** Each non-adopter combines its individual sustainability preference and the observed peer adoption proportion, weighted by the social influence parameter.

5. **Evaluate adoption threshold:** If the decision score is greater than or equal to the decision threshold, the agent is selected for adoption.

6. **Update adoption states:** After all agents have been evaluated, the selected agents change their adoption status to `True` simultaneously.

7. **Record adoption:** The total number of adopters is counted and converted into an adoption percentage.

### Scheduling

The model repeats these processes for 20 simulation steps under the baseline configuration.

The order in which agents are evaluated does not affect adoption decisions within a step because adoption changes are applied only after all evaluations are completed.

An agent who adopts during a particular step can influence other agents only from the following step onward.

Adoption is irreversible. Agents do not leave the network, change preferences, or become non-adopters again.

### Simulation Termination

The simulation ends after the specified number of steps.

The model returns the initial adoption percentage, final adoption percentage, adoption history, and total number of agents.



## 4. Design Concepts

### 4.1 Basic Principles

The model is based on the principles of social influence, behavioural diffusion, and threshold-based adoption.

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

Each agent follows five randomly selected other agents.

The adoption behaviour of followed users contributes to the decision score of a non-adopting agent.

An agent who adopts during one simulation step can influence its followers in subsequent steps.

### 4.9 Stochasticity

Randomness is involved in assigning individual sustainability preferences and generating social network connections.

Preferences are randomly drawn from a uniform distribution between 0 and 1.

Network connections are randomly selected during initialization.

A random seed controls the initialization process and allows simulations to be reproduced.

Given the same parameter values and random seed, the simulation produces the same results.

### 4.10 Collectives

The model does not explicitly define groups, organizations, or communities as separate entities.

However, collective adoption patterns may emerge from interactions between individual agents.

The overall adoption rate is calculated across the entire population.

### 4.11 Observation

The current model records the percentage of agents who have adopted sustainable purchasing behaviour.

The main outputs are:

- Initial adoption rate.
- Final adoption rate.
- Adoption rate at each simulation step.

These outputs allow the analysis of adoption patterns over time.

Planned experiments will additionally investigate cascade magnitude, adoption speed, and potential tipping points under different parameter settings.

These additional measures are not yet explicitly implemented as separate model outputs.



## 5. Initialization

### 5.1 Agent Creation

At the beginning of each simulation, the model creates a population of 100 social media users under the baseline configuration.

Each agent is assigned:
- A unique identification number (`user_id`) from 1 to 100.
- An individual sustainability preference (`sustainable_preference`).
- An initial adoption status (`adopted`), initially set to `False`.

### 5.2 Sustainability Preferences

Each agent receives a sustainability preference randomly generated from a uniform distribution between 0 and 1.

This introduces heterogeneity into the population, meaning agents differ in their individual tendency to adopt sustainable purchasing behaviour.

Preferences remain constant throughout the simulation.

### 5.3 Social Network Initialization

Each agent is randomly connected to five other agents.

Connections are directed, meaning an agent observes the adoption behaviour of the users it follows, but those users do not necessarily follow it back.

Self-connections and duplicate connections within an agent's list are excluded.

The network is generated once and remains unchanged throughout the simulation.

### 5.4 Initial Adoption

After preferences and network connections have been established, the model determines the initial adopters.

Agents whose sustainability preference is greater than or equal to 0.8 are assigned an adoption status of `True`.

All other agents remain non-adopters.

The initial number of adopters is counted and converted into a percentage of the total population.

### 5.5 Random Seed and Reproducibility

The model uses a pseudorandom number generator initialized with a specified random seed.

The baseline seed is 42.

Using the same seed and model parameters reproduces the same initial agent preferences, network connections, and simulation outcomes.

Different seeds can be used in repeated experiments to investigate variability in adoption patterns.

### 5.6 Baseline Initial Conditions

| Component | Initial setting |
|---|---|
| Number of agents | 100 |
| Initial adoption status | `False` before assigning initial adopters |
| Sustainability preference | Uniform random distribution between 0 and 1 |
| Connections per agent | 5 |
| Network structure | Random, directed, and fixed |
| Initial adoption threshold | 0.8 |
| Random seed | 42 |

These settings define the baseline simulation. Experiments involving different initial adoption conditions are planned but are not yet implemented as adjustable initialization parameters.



## 6. Input Data

### 6.1 External Data

The current model does not use external empirical datasets as inputs.

No real social media user data, purchasing records, survey responses, or observed social network connections are imported into the simulation.

The model is exploratory and uses theoretically motivated assumptions to investigate behavioural diffusion.

### 6.2 Internally Generated Data

Agent sustainability preferences and social network connections are generated randomly during initialization.

Each agent receives a sustainability preference sampled from a uniform distribution between 0 and 1.

Each agent is also assigned five randomly selected followed users.

These generated attributes determine the initial conditions and influence subsequent adoption decisions.

### 6.3 Parameter Inputs

The simulation uses the following configurable inputs:

- `num_users`: Number of simulated agents.
- `social_influence`: Relative weight assigned to peer adoption behaviour.
- `decision_threshold`: Minimum decision score required for adoption.
- `simulation_steps`: Number of simulation steps.
- `seed`: Random seed used for reproducibility.

The number of followed users and the initial adoption preference threshold are currently fixed within the model implementation.

### 6.4 Limitations of Input Data

Because the model does not use empirical consumer or social network data, its parameter values and agent characteristics are not calibrated to a specific population.

The simulation is intended to explore possible behavioural mechanisms and patterns rather than predict actual sustainable purchasing rates.

Future research could incorporate survey data, empirical social network structures, or observed purchasing behaviour to improve realism and validation.



## 7. Submodels

This section describes the individual mechanisms implemented in the agent-based model. The submodels are executed within the `run_simulation()` function in `model.py`.

### 7.1 Social Network Formation

**Purpose:** Establish the connections through which agents observe other users' adoption behaviour.

**Inputs:**
- Population of agents (`num_users`).
- Number of followed users per agent (5).
- Random seed (`seed`).

**Process:**

For each agent, the model creates a list of all other agents, excluding the agent itself.

Each agent follows up to five distinct other agents, randomly selected without replacement. For the baseline population of 100 agents, each agent follows exactly five users. For populations smaller than six agents, the number of followed users is reduced to the number of available other agents.

These connections represent the users whose adoption status the agent can observe.

The connections are directed: if Agent A follows Agent B, Agent B does not necessarily follow Agent A.

**Output:** A fixed social network represented by a dictionary linking each agent's ID to the IDs of its followed users.

The network is generated once and remains unchanged during the simulation.

### 7.2 Initial Adoption

**Purpose:** Determine which agents have already adopted sustainable purchasing behaviour before social influence updates begin.

**Inputs:**
- Individual sustainability preference (`sustainable_preference`).
- Initial adoption preference threshold (0.8).

**Decision Rule:**

An agent becomes an initial adopter if:

` sustainable_preference >= 0.8 `

Agents who do not meet this condition remain non-adopters.

**Output:** Initial adoption statuses and the initial adoption percentage.

The number of initial adopters depends on the randomly generated sustainability preferences.

### 7.3 Social Influence Calculation

**Purpose:** Measure the adoption behaviour observed by each non-adopting agent.

**Inputs:**
- The agent's followed users.
- Adoption status of those users.

**Process:**

For each non-adopter, the model counts how many followed users have already adopted sustainable purchasing behaviour.

The peer adoption proportion is calculated as:

`peer_adoption = adopted_friends / total_followed_users`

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

`D_i = (1 - alpha) * P_i + alpha * S_i`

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

### 7.6 Adoption Observation

**Purpose:** Measure the spread of sustainable purchasing behaviour across the network.

**Inputs:**
- Adoption status of every agent.
- Total number of agents.

**Process:**

At initialization and after each simulation step, the model counts the total number of adopters.

The adoption percentage is calculated as:

`adoption_rate = (number_of_adopters / num_users) * 100`

The adoption percentage is added to the adoption history.

**Outputs:**
- Initial adoption percentage.
- Final adoption percentage.
- Adoption history across simulation steps.
- Total number of agents.

The baseline simulation records 21 adoption values: one initial value at step 0 and one value after each of 20 simulation steps.

### 7.7 Planned Analysis of Adoption Cascades and Tipping Points

The current model provides adoption history data that can be used to investigate patterns of behavioural diffusion.

The experimental analysis will examine:

1. **Cascade magnitude:** The number or proportion of additional agents who adopt beyond the initial adopters.
2. **Adoption speed:** The increase in adoption between consecutive simulation steps.
3. **Influence of parameters:** Differences in adoption outcomes under different social influence strengths and initial conditions.
4. **Potential tipping points:** Whether small changes in parameter values produce substantial and reproducible changes in collective adoption outcomes.

These measures will be calculated during the experimental analysis.

The current model does not explicitly identify tipping points or classify cascades automatically.

A rapid increase in adoption during one simulation is not sufficient evidence of a system-level tipping point. Such behaviour must be investigated through repeated simulations and comparisons across parameter values.

The current model uses a fixed random network and irreversible adoption. These assumptions may influence whether adoption cascades emerge and whether sharp transitions can be observed.

Therefore, the findings will be interpreted as outcomes of a simplified theoretical model rather than predictions of real-world consumer behaviour.
