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
