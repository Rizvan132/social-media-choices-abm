# ODD Protocol: Adoption Cascades and Potential Tipping Points in Sustainable Purchasing Behaviour

**Model Version:** 2 (aligned with `main` branch implementation)  
**Code Implementation:** [`model.py`](model.py) (`SocialMediaUser` class and `run_simulation()` function)  
**Companion Documentation:** [`EXPERIMENTS.md`](EXPERIMENTS.md) (experimental protocol) and [`LITERATURE_REVIEW.md`](LITERATURE_REVIEW.md) (theoretical background and references)

This model description is structured around the seven standard elements of the ODD (Overview, Design concepts, Details) protocol updated by Grimm et al. (2020). All mechanisms documented below reflect the implemented Version 2 Python code; upcoming parameter sweeps and statistical analyses are clearly distinguished as planned experimental procedures.

---

## 1. Purpose and Patterns

### 1.1 Model Purpose
This agent-based model (ABM) explores how sustainable purchasing behaviour diffuses across an online social network and examines the conditions under which individual adoption decisions scale into collective adoption cascades or abrupt, tipping-like transitions.

Simulated agents represent individual social media users who hold heterogeneous personal preferences for sustainability and observe the purchasing adoption status of the peers they follow. By systematically varying the strength of social influence and the initial share of adopters, the model investigates how micro-level social interactions shape macro-level diffusion outcomes.

**Core Research Question:**  
*Under what conditions do adoption cascades and potential tipping points emerge in sustainable purchasing behaviour within an online social network?*

Rather than forecasting real-world consumer sales, the model serves as a theory-driven exploratory tool. Its numerical parameters are stylized modelling assumptions designed to distinguish three qualitative diffusion regimes:
1. **Limited diffusion:** Adoption stalls shortly after initialization with minimal peer spread.
2. **Gradual adoption:** Adoption propagates steadily across multiple simulation rounds.
3. **Rapid adoption cascades:** Peer reinforcement triggers a substantial, self-reinforcing surge in collective adoption.

### 1.2 Patterns of Interest
Model behaviour is evaluated against five primary macroscopic patterns grounded in the literature:

* **Adoption trajectory over time:** How the overall percentage of adopters evolves from initialization (`Step 0`) until termination.
* **Cascade magnitude:** Total additional adoption generated beyond the initial adopter seed (measured in percentage points).
* **Adoption speed:** The rate of diffusion across discrete steps, captured specifically by the largest single-step jump in adoption.
* **Sensitivity to initial conditions:** How varying the starting proportion and selection rule of initial adopters alters final diffusion levels.
* **Potential tipping-like transitions:** Whether small, incremental shifts in social influence strength or initial adoption produce sharp, reproducible jumps in final collective adoption.

To evaluate these patterns, Version 2 tracks full adoption trajectories, initial and final adoption rates, cascade magnitude, maximum single-step adoption gain, stabilization status, and a binary large-cascade indicator. These patterns draw on threshold-based collective behaviour and network cascade theory (Granovetter, 1978; Watts, 2002; Wiedermann et al., 2020), empirical evidence of peer effects in sustainable consumption (Arce Salazar et al., 2013; Xu et al., 2026), nonlinear pro-environmental dynamics (Kaaronen & Strelkovskii, 2020), and complex contagion in online networks (Centola, 2010).

As detailed in `EXPERIMENTS.md`, observing higher final adoption alone does not prove a socially driven cascade—outcomes must be benchmarked against zero-social-influence controls and verified across repeated random seeds before inferring any tipping-like behaviour.

---

## 2. Entities, State Variables and Scales

### 2.1 Entities and Agent State Variables
The model contains a single type of entity: individual social media users implemented via the `SocialMediaUser` dataclass in `model.py`. Each agent represents a potential adopter of sustainable purchasing behaviour and is defined by three state variables:

| State Variable | Type | Range / Values | Description & Dynamics |
|---|---|---|---|
| `user_id` | `int` | `1` to `num_users` | Unique sequential identifier assigned at creation; static. |
| `sustainable_preference` | `float` | `[0.0, 1.0)` | Intrinsic inclination toward sustainable purchasing; static throughout a run. |
| `adopted` | `bool` | `False` or `True` | Current adoption status; transitions from `False` to `True` irreversibly. |

### 2.2 Network Structure
Agents are embedded in a static, directed online social network (`simulation_connections`). During initialization, each agent is assigned `min(connections_per_user, num_users - 1)` distinct other agents whom it follows.
* **Directionality:** Connections represent observation links—if Agent A follows Agent B, Agent A observes Agent B's adoption status, without requiring Agent B to follow Agent A back.
* **Constraints:** Self-following (`user_id == friend_id`) and duplicate links within an agent's follow list are strictly excluded.
* **Permanence:** Network links are generated once at initialization and remain fixed for the entire simulation.

### 2.3 Global Model Parameters
All agents share common global rules and parameter settings passed into `run_simulation()`. Heterogeneity across agents arises solely from their individual `sustainable_preference` values and their local sets of followed users.

| Parameter | Baseline Default | Valid Range | Description |
|---|---|---|---|
| `num_users` | `100` | Integer $\ge 1$ | Total number of simulated social media users. |
| `social_influence` | `0.5` | Float in `[0.0, 1.0]` | Relative weight ($\alpha$) placed on observed peer adoption vs. personal preference. |
| `decision_threshold` | `0.5` | Float in `[0.0, 1.0]` | Minimum weighted decision score ($\theta$) required for a non-adopter to adopt. |
| `simulation_steps` | `100` | Integer $\ge 1$ | Maximum number of discrete synchronous update rounds. |
| `seed` | `42` | Integer | Seed passed to Python's local `random.Random(seed)` generator for reproducibility. |
| `initial_adoption_rate` | `0.20` | Float in `[0.0, 1.0]` | Target fraction of the population initialized as adopters at Step 0. |
| `connections_per_user` | `5` | Integer $\ge 0$ | Number of distinct peers each user follows (capped at `num_users - 1`). |
| `seeding_strategy` | `"preference"` | `"preference"` or `"random"` | Rule for selecting initial adopters (`"preference"` picks highest preferences; `"random"` samples uniformly). |

*Note on Large Cascade Classification:* A fixed analytical threshold of `30.0` percentage points (`cascade_magnitude >= 30.0`) is built into `run_simulation()` to flag large cascades; alternative thresholds (such as 20 or 40 percentage points) can be evaluated post-hoc during experimental analysis.

### 2.4 Temporal and Spatial Scales
* **Temporal Scale:** Time advances in discrete, abstract steps (`Step 0` for initialization, followed by `Step 1` up to `simulation_steps`). Each step represents one synchronous round in which all non-adopters evaluate their followed peers and decide whether to adopt. Simulations terminate early if a full step produces zero new adopters. Steps are not mapped to specific calendar units (such as days or weeks).
* **Spatial Scale:** There is no physical or geographical space; all interactions take place strictly across the directed social network topology.


---

## 3. Process Overview and Scheduling

The model advances in discrete time steps and follows a **synchronous updating** schedule. During each step, every non-adopting agent evaluates its adoption decision using the network states observed at the start of that step, and all qualifying agents update their status simultaneously at the end of the step.

### 3.1 Initialization (Before Step 1)
Before the simulation loop begins, `run_simulation()` executes the following steps in order:
1. **Validate inputs and seed RNG:** Check that numeric parameters fall within valid ranges and initialize a local pseudorandom number generator using `rng = random.Random(seed)`.
2. **Create agents:** Instantiate `num_users` `SocialMediaUser` agents with sequential `user_id` values (`1` to `num_users`) and `adopted = False`.
3. **Assign preferences:** Generate each agent's `sustainable_preference` randomly on $[0, 1)$ using `rng.random()`.
4. **Build social network:** Connect each agent to `min(connections_per_user, num_users - 1)` distinct other agents sampled without replacement via `rng.sample()`, excluding self-connections and duplicates.
5. **Determine initial adopters:** Calculate `num_initial_adopters = round(num_users * initial_adoption_rate)`.
6. **Apply seeding strategy:** Select initial adopters either by sorting agents in descending order of `sustainable_preference` (`"preference"`) or by shuffling a copy of the agent list (`"random"`). Any other strategy raises a `ValueError`.
7. **Set initial adoption states:** Set `adopted = True` for the selected initial adopters.
8. **Record Step 0 baseline:** Compute the initial adoption percentage (rounded to 10 decimal places) as the first entry in `adoption_history`, and initialize `stabilized = False` and `stabilization_time = None`.

### 3.2 Processes Within Each Simulation Step
In each step `step` from `0` to `simulation_steps - 1`, the model performs these actions sequentially:
1. **Identify non-adopters:** Skip agents who have already adopted (`adopted == True`).
2. **Observe followed users:** Check the current adoption status of each non-adopter's `followed_users`.
3. **Calculate peer adoption:** Divide the number of adopted followed users by `len(followed_users)` (set to `0` if the agent follows nobody).
4. **Calculate decision score:** Combine personal preference and observed peer adoption using the global `social_influence` weight:
   $$\text{decision\_score} = (1 - \text{social\_influence}) \times \text{sustainable\_preference} + \text{social\_influence} \times \text{peer\_adoption}$$
5. **Evaluate threshold:** If `decision_score >= decision_threshold`, add the agent to a temporary `new_adopters` list.
6. **Update states synchronously:** Once all non-adopters have been evaluated, set `adopted = True` for every agent in `new_adopters`.
7. **Record adoption rate:** Count total adopters, convert to a percentage rounded to 10 decimal places, and append it to `adoption_history`.
8. **Check stabilization:** If `new_adopters` is empty, record stabilization and exit the loop; otherwise continue to the next step.

### 3.3 Scheduling Rules
* **Order independence:** Because state changes are buffered in `new_adopters` until all agents are evaluated, the order in which agents are processed within a step does not affect the outcome.
* **One-step influence lag:** Agents who adopt during step $t$ only influence their followers starting in step $t + 1$.
* **Irreversibility:** Once an agent adopts (`adopted = True`), it remains an adopter for the rest of the simulation, and neither preferences nor network links change.

### 3.4 Simulation Termination
A simulation run ends under one of two conditions:
* **Stabilization confirmed:** A completed step produces no new adopters (`not new_adopters`). The model sets `stabilized = True`, records `stabilization_time = step + 1`, and breaks out of the loop. Because preferences, connections, and parameters remain fixed, no further adoption can occur after a no-change step.
* **Maximum steps reached:** The simulation completes all `simulation_steps` rounds without observing a no-change step, keeping `stabilized = False` and `stabilization_time = None`.

After termination, `run_simulation()` calculates `cascade_magnitude`, `max_adoption_increase`, and `large_cascade` from `adoption_history` and returns the nine output metrics described in Sections 4.11 and 7.6–7.8.

---

## 4. Design Concepts

### 4.1 Basic Principles
The model combines threshold-based collective behaviour, local social influence, and behavioural diffusion across an online social network. Each non-adopting agent computes an adoption decision score as a convex combination of its intrinsic sustainability preference and the share of followed peers who have already adopted. General threshold and network cascade mechanisms draw on Granovetter (1978), Watts (2002), and Wiedermann et al. (2020), while sustainable consumption and online contagion contexts are motivated by Arce Salazar et al. (2013), Kaaronen and Strelkovskii (2020), and Centola (2010). The specific weighted scoring equation and parameter defaults represent stylized theoretical assumptions rather than empirically estimated laws.

### 4.2 Emergence
Macro-level diffusion trajectories, cascade magnitudes, and potential tipping-like transitions emerge endogenously from repeated local interactions among heterogeneous agents. Although individual agents obey a simple deterministic threshold rule, feedback through directed network ties can produce qualitatively distinct system outcomes—ranging from stalled diffusion to rapid population-wide cascades—depending on social influence strength and initial adoption levels.

### 4.3 Adaptation
Agents adapt their adoption state (`adopted` changing from `False` to `True`) whenever their decision score reaches or exceeds `decision_threshold`. However, agents do not adapt their underlying `sustainable_preference`, modify their decision rule, or rewire their network connections during a simulation. Once adopted, an agent's state is irreversible.

### 4.4 Objectives
Agents do not optimize an explicit utility, payoff, or environmental objective function. Instead, non-adopters follow a rule-based threshold heuristic driven by personal sustainability preference and observed peer adoption.

### 4.5 Learning
No individual or social learning mechanism is implemented. Agents do not update beliefs, adjust preferences based on past outcomes, or alter how they weigh social signals over time.

### 4.6 Prediction
Agents do not form expectations or anticipate future adoption trends. All decisions depend solely on current personal preferences and the peer adoption states observed at the start of the active simulation step.

### 4.7 Sensing
Each non-adopting agent senses the binary `adopted` status of the specific users in its `followed_users` list and aggregates them into a local peer adoption proportion. Agents cannot observe the global population adoption rate, the preferences of other users, or the broader network topology beyond their direct follow list.

### 4.8 Interaction
Agents interact indirectly through a fixed, directed network (`simulation_connections`). Connections are asymmetric: Agent A observing Agent B does not imply that Agent B observes Agent A. When an agent adopts at the end of step $t$, its updated status becomes visible to its followers at the beginning of step $t + 1$.

### 4.9 Stochasticity
Stochasticity enters strictly during initialization (`Step 0`) via an isolated `random.Random(seed)` generator:
* **Personal preferences:** Sampled uniformly on $[0, 1)$ via `rng.random()`.
* **Network ties:** Followed user IDs are sampled without replacement via `rng.sample()`.
* **Random seeding (when selected):** Initial adopters are chosen by shuffling a shallow copy of the user list via `rng.shuffle()`.

Once initialization finishes, all state transitions are completely deterministic. Because preferences and network edges are generated before `seeding_strategy` is applied, varying `social_influence`, `initial_adoption_rate`, or `seeding_strategy` under a fixed `seed`, `num_users`, and `connections_per_user` preserves identical agent preferences and network structures. Moreover, increasing `initial_adoption_rate` within the same strategy produces nested initial adopter sets.

### 4.10 Collectives
The model contains no explicit groups, communities, or institutional entities; collective adoption patterns arise purely from pairwise directed network ties and are summarized at the population level.

### 4.11 Observation
At `Step 0` and after each simulation round, `run_simulation()` records the population adoption percentage (`round(adopters / num_users * 100, 10)`). Upon termination, the function returns a nine-key dictionary summarizing the run:

| Output Key | Type | Unit / Range | Description |
|---|---|---|---|
| `initial_adoption` | `float` | `0.0`–`100.0` (%) | Population adoption percentage recorded at Step 0. |
| `final_adoption` | `float` | `0.0`–`100.0` (%) | Population adoption percentage at simulation termination. |
| `adoption_history` | `list[float]` | `0.0`–`100.0` (%) | Step-by-step adoption percentages from Step 0 through the final step (including the final zero-change step if stabilized; unpadded afterward). |
| `total_users` | `int` | $\ge 1$ | Total number of simulated agents (`num_users`). |
| `stabilized` | `bool` | `True` / `False` | Indicates whether the simulation stopped early due to a step with zero new adopters. |
| `stabilization_time` | `int` or `None` | `1`–`simulation_steps` | First completed step (`step + 1`) with zero new adopters, or `None` if unstabilized. |
| `cascade_magnitude` | `float` | Percentage points | Net gain in adoption (`final_adoption - initial_adoption`). |
| `max_adoption_increase` | `float` | Percentage points | Largest single-step jump between consecutive entries in `adoption_history`. |
| `large_cascade` | `bool` | `True` / `False` | `True` if `cascade_magnitude >= 30.0`, otherwise `False`. |

Higher-level multi-run metrics—such as large-cascade probabilities across seeds, net effects relative to zero-influence controls, and screening for tipping-like transitions—are computed outside `run_simulation()` during experimental analysis (see `EXPERIMENTS.md`).


## 5. Initialization

### 5.1 Agent Creation
At the start of a simulation (`Step 0`), `run_simulation()` instantiates `num_users` agents (`100` under baseline settings) using the `SocialMediaUser` dataclass. Each agent is initialized with:
* **`user_id`:** Sequential integer identifier from `1` to `num_users`.
* **`sustainable_preference`:** Continuous float sampled independently at initialization.
* **`adopted`:** Boolean flag initialized to `False` for all agents prior to initial adopter seeding.

### 5.2 Sustainability Preferences
Each agent's `sustainable_preference` is drawn independently from a continuous uniform distribution on $[0, 1)$ via `rng.random()`. This introduces baseline heterogeneity in intrinsic willingness to adopt sustainable purchasing behaviour. Preferences remain static throughout the entire simulation.

### 5.3 Social Network Initialization
Following preference assignment, the model constructs a static, directed social network (`simulation_connections`). Each agent is connected to `min(connections_per_user, num_users - 1)` distinct other agents (`5` by default), sampled without replacement via `rng.sample()`.
* **Asymmetry:** Connections are directed—Agent A following Agent B allows Agent A to observe Agent B's adoption status, without requiring Agent B to follow Agent A.
* **Exclusions:** Self-loops (`user_id == other_id`) and duplicate links within an agent's follow list are prohibited.
* **Static topology:** The network is generated once at initialization and remains fixed across all simulation steps.

### 5.4 Initial Adoption Seeding
Once preferences and network connections are created, the model determines the exact count of initial adopters:
$$\text{num\_initial\_adopters} = \text{round}(\text{num\_users} \times \text{initial\_adoption\_rate})$$
Python's `round()` applies round-half-to-even rounding; consequently, in very small populations, the realized initial adoption percentage may differ slightly from the requested `initial_adoption_rate`.

Two seeding strategies are supported:
* **`"preference"` (default):** Sorts agents in descending order of `sustainable_preference` (preserving original `user_id` order on ties) and selects the top `num_initial_adopters` agents.
* **`"random"`:** Creates a shallow copy of `simulation_users`, shuffles the copy using `rng.shuffle()`, and selects the first `num_initial_adopters` agents while keeping the underlying population list ordered by `user_id`.

Selected agents have their `adopted` status set to `True`, and the initial adoption percentage is recorded at `Step 0` before any social influence updates occur. Under baseline settings (`num_users = 100`, `initial_adoption_rate = 0.20`), both strategies initialize exactly `20` adopters, though their identities differ.

### 5.5 Random Seed and Reproducibility
All stochastic operations use an isolated `random.Random(seed)` instance (`seed = 42` by default). Calling `run_simulation()` with identical parameters and an explicit seed in a compatible Python environment (`requires-python = ">=3.15"`, standard library only) reproduces identical preferences, network links, initial adopters, and trajectories. Because random draws execute in a fixed sequence—preferences first, network connections second, and random seeding shuffle third—varying `social_influence`, `initial_adoption_rate`, or `seeding_strategy` for a fixed seed preserves the underlying population preferences and network structure.

### 5.6 Baseline Initial Conditions

| Component | Baseline Setting |
|---|---|
| Number of agents (`num_users`) | `100` |
| Initial status before seeding (`adopted`) | `False` |
| Sustainability preference distribution | Uniform on $[0, 1)$ |
| Followed peers per agent (`connections_per_user`) | `5` |
| Network structure | Random, directed, static, no self-loops or duplicates |
| Initial adoption rate (`initial_adoption_rate`) | `0.20` (`20` initial adopters) |
| Seeding strategy (`seeding_strategy`) | `"preference"` |
| Random seed (`seed`) | `42` |

---

## 6. Input Data

### 6.1 External Data
The model uses no external empirical datasets. No real-world social media graphs, consumer survey records, or empirical purchasing logs are imported; the simulation operates purely as a stylized theoretical laboratory.

### 6.2 Internally Generated Data
All agent attributes and network ties are generated internally during `Step 0` using the seeded pseudorandom number generator (`rng.random()` for preferences, `rng.sample()` for directed peer links, and `rng.shuffle()` when `seeding_strategy == "random"`).

### 6.3 Parameter Inputs and Validation
`run_simulation()` accepts eight configurable arguments validated prior to simulation execution:

| Parameter | Accepted Input / Constraint | Validation Behaviour |
|---|---|---|
| `num_users` | Integer $\ge 1$ | Raises `ValueError` if `< 1`. |
| `social_influence` | Float/int in $[0.0, 1.0]$ | Raises `ValueError` if outside `[0, 1]`. |
| `decision_threshold` | Float/int in $[0.0, 1.0]$ | Raises `ValueError` if outside `[0, 1]`. |
| `simulation_steps` | Integer $\ge 1$ | Raises `ValueError` if `< 1`. |
| `seed` | Integer (recommended) | Passed directly to `random.Random(seed)`. |
| `initial_adoption_rate` | Float/int in $[0.0, 1.0]$ | Raises `ValueError` if outside `[0, 1]`. |
| `connections_per_user` | Integer $\ge 0$ | Raises `ValueError` if `< 0`; capped at `num_users - 1`. |
| `seeding_strategy` | `"preference"` or `"random"` | Raises `ValueError("Invalid seeding strategy")` otherwise. |

*Note:* Numeric range checks reject out-of-bounds values and unsupported seeding strings, though Python type edge cases (such as `bool` subclasses of `int`) are not separately filtered. Experimental parameter grids are documented separately in `EXPERIMENTS.md`.

### 6.4 Limitations of Input Data
Because preferences and network links are synthetically generated rather than empirically calibrated, numerical outputs represent qualitative theoretical patterns rather than quantitative forecasts of real consumer markets. Incorporating empirical social network topologies or survey-calibrated preference distributions remains a direction for future extensions.

---

## 7. Submodels

All submodels below are executed sequentially inside `run_simulation()` in `model.py`.

### 7.1 Social Network Formation
* **Purpose:** Establish directed observation links between users.
* **Process:** For each agent $i$, construct `possible_friends` containing all other user IDs ($j \neq i$) and sample `min(connections_per_user, len(possible_friends))` distinct IDs via `rng.sample()`.
* **Output:** Dictionary `simulation_connections` mapping each `user_id` to its list of followed peer IDs.

### 7.2 Initial Adoption
* **Purpose:** Assign initial adopter status prior to Step 1.
* **Process:** Compute `num_initial_adopters = round(num_users * initial_adoption_rate)`. Rank users by descending `sustainable_preference` (`"preference"`) or shuffle a copy of `simulation_users` via `rng.shuffle()` (`"random"`), raising `ValueError` for invalid strategies, and set `user.adopted = True` for the first `num_initial_adopters` agents.
* **Output:** Updated initial `adopted` flags and `Step 0` adoption percentage.

### 7.3 Social Influence Calculation
* **Purpose:** Quantify local peer adoption observed by each non-adopter.
* **Process:** Let $F_i$ denote the set of users followed by non-adopter $i$, and $A_j(t) \in \{0, 1\}$ denote user $j$'s adoption state at the start of step $t$. Observed peer adoption is:
  $$S_i(t) = \begin{cases} \dfrac{1}{\vert{}F_i\vert{}} \sum_{j \in F_i} A_j(t), & \vert{}F_i\vert{} > 0 \\ 0, & \vert{}F_i\vert{} = 0 \end{cases}$$
* **Output:** Peer adoption proportion $S_i(t) \in [0.0, 1.0]$.

### 7.4 Adoption Decision
* **Purpose:** Evaluate whether a non-adopting agent adopts during step $t$.
* **Decision Rule:** Each non-adopter computes a weighted decision score combining intrinsic preference $P_i$ and peer adoption $S_i(t)$ with social influence weight $\alpha$ (`social_influence`):
  $$D_i(t) = (1 - \alpha) P_i + \alpha S_i(t)$$
  Agent $i$ adopts if and only if $D_i(t) \ge \theta$ (`decision_threshold`).
* **Effective Peer Threshold Interpretation:** For $\alpha > 0$, rearranging $D_i(t) \ge \theta$ yields an agent-specific effective peer adoption requirement:
  $$S_i(t) \ge \frac{\theta - (1 - \alpha) P_i}{\alpha}$$
  Under baseline settings ($\alpha = 0.5, \theta = 0.5$), agents with $P_i \ge 0.5$ adopt immediately at Step 1 regardless of peer adoption ($S_i \ge 0$), whereas agents with $P_i < 0.5$ require $S_i(t) \ge 1 - 2P_i$ (between 1 and 5 adopted peers out of 5). When $\alpha = 0$, decisions depend solely on $P_i \ge \theta$.
* **Worked Example:** If $P_i = 0.4$, $\alpha = 0.5$, $\theta = 0.5$, and 3 of 5 followed peers have adopted ($S_i = 0.6$), then $D_i = (1 - 0.5)(0.4) + 0.5(0.6) = 0.5 \ge 0.5$, so the agent adopts.

### 7.5 Adoption State Updating
* **Purpose:** Apply adoption transitions synchronously across the population.
* **Process:** Qualifying non-adopters are collected into `new_adopters` during step evaluation. Once all non-adopters are evaluated, `user.adopted = True` is set simultaneously for every agent in `new_adopters`. Newly adopted agents only influence their followers starting in step $t + 1$, and adoption is irreversible.

### 7.6 Adoption Observation
* **Purpose:** Record macro-level adoption trajectories.
* **Process:** At `Step 0` and at the end of each step, total adopters are converted into a percentage rounded to 10 decimal places (`round((adopters / num_users) * 100, 10)`) and appended to `adoption_history`. Rounding is applied only to recorded percentages, not to internal decision scores.

### 7.7 Stabilization Detection
* **Purpose:** Terminate simulation runs upon reaching an absorbing state.
* **Process:** If `new_adopters` is empty after a completed step, the model sets `stabilized = True`, records `stabilization_time = step + 1`, and exits the loop. If `simulation_steps` completes without a zero-change step, `stabilized` remains `False` and `stabilization_time` remains `None`.

### 7.8 Cascade Metrics
* **Purpose:** Summarize diffusion magnitude, speed, and large-cascade occurrence upon termination.
* **Calculations:**
  * `cascade_magnitude = round(final_adoption - initial_adoption, 10)`
  * `max_adoption_increase`: Maximum single-step difference `round(adoption_history[t] - adoption_history[t - 1], 10)` across consecutive recorded steps (`0.0` if no steps occurred).
  * `large_cascade = cascade_magnitude >= 30.0`

### 7.9 Baseline Model Verification
Running `run_simulation()` with default parameters (`num_users=100`, `social_influence=0.5`, `decision_threshold=0.5`, `simulation_steps=100`, `seed=42`, `initial_adoption_rate=0.20`, `connections_per_user=5`, `seeding_strategy="preference"`) yields:
* **Initial adoption (`Step 0`):** `20.0%`
* **Final adoption:** `66.0%`
* **Cascade magnitude:** `46.0` percentage points (`large_cascade = True`)
* **Maximum single-step increase:** `7.0` percentage points (from `36.0%` at Step 3 to `43.0%` at Step 4)
* **Stabilization:** `stabilized = True` at `stabilization_time = 14` (`adoption_history` has 15 entries from Step 0 to Step 14, with Step 13 and Step 14 both at `66.0%`).

### 7.10 Planned Simulation Experiments
Systematic parameter sweeps and statistical comparisons are specified in `EXPERIMENTS.md` and executed outside `run_simulation()`, including:
* A primary grid varying `social_influence` across 21 values (`0.00` to `1.00` in increments of `0.05`) and `initial_adoption_rate` across 5 levels (`0.05, 0.10, 0.15, 0.20, 0.25`)
