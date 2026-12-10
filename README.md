# Exploring Adoption Cascades and Potential Tipping Points in Sustainable Purchasing Behaviour: An Agent-Based Model

## Course
Applied Systems Sciences 1  
University of Graz  
Winter Semester 2026/27

## Topic
Social Media and Everyday Choices

## Research Question
Under what conditions do adoption cascades and potential tipping points emerge in sustainable purchasing behaviour within an online social network?

## Project Overview
This project investigates how sustainable purchasing behaviour spreads through an online social network and under which conditions adoption may develop into a broader cascade.

We use an agent-based model (ABM) developed in Python to simulate social media users with different sustainability preferences who are influenced by the adoption behaviour of other users in their network.

The aim is to understand how individual decisions, social interactions, and initial adoption conditions contribute to collective patterns of behavioural diffusion.

The project also investigates whether certain parameter settings produce sharp changes in collective adoption behaviour that may indicate potential tipping points.

## Research Objectives
1. Investigate how social influence strength affects the diffusion of sustainable purchasing behaviour.
2. Examine how initial adoption conditions influence the size and speed of adoption cascades.
3. Compare conditions under which adoption spreads rapidly, gradually, or remains limited.
4. Explore whether changes in model parameters produce evidence of potential system-level tipping points.

## Model Description

### Agents
Agents represent individual social media users.

Each agent has:
- A unique identification number.
- An individual sustainability preference between 0 and 1.
- An adoption status indicating whether sustainable purchasing behaviour has been adopted.

### Environment
The environment is a simplified online social network.

Each agent follows five randomly selected other agents. The network remains fixed during a simulation.

### Initial Adoption
Agents with sustainability preferences of at least 0.8 are initially classified as adopters.

### Social Influence and Adoption Decision
Each non-adopting agent observes the proportion of followed users who have already adopted.

The decision score is calculated as:

Decision Score = (1 − α) × Individual Preference + α × Peer Adoption Proportion

Where α represents social influence strength.

An agent adopts if its decision score reaches the decision threshold.

Once an agent adopts, it remains an adopter for the rest of the simulation.

### Simulation Process
The model operates in discrete time steps.

At each step:
1. Non-adopting agents observe the adoption status of their followed users.
2. Each non-adopter calculates its decision score.
3. Agents meeting the threshold are selected for adoption.
4. New adoption decisions are applied simultaneously.
5. The overall adoption rate is recorded.

## Current Baseline Parameters
- Number of agents: 100
- Social connections per agent: 5
- Social influence strength: 0.5
- Decision threshold: 0.5
- Initial adoption preference threshold: 0.8
- Simulation steps: 20
- Random seed: 42

## Current Model Outputs
The implemented Python model records:
- Initial adoption rate.
- Final adoption rate.
- Adoption rate at each simulation step.

## Planned Experiments
We plan to investigate:
- Different strengths of social influence.
- Different initial adoption conditions.
- Adoption patterns across repeated simulation runs.
- Cascade magnitude and adoption speed.
- Potential abrupt changes in adoption outcomes across parameter settings.

Changes to initial adoption conditions and additional cascade metrics are planned extensions and are not yet fully implemented.

## Important Assumptions and Limitations
- Agents are simplified representations of social media users.
- Individual sustainability preferences are randomly generated.
- Social connections are randomly generated and remain fixed.
- Adoption is irreversible.
- No empirical purchasing data are currently used to calibrate the model.
- The model represents adoption of purchasing behaviour, not actual purchasing transactions.
- The existence of a system-level tipping point has not yet been established.

## Project Status
A working Python simulation has been developed.

The research direction has been refined to focus on adoption cascades and potential tipping points. The ODD specification, experiment design, and additional analysis are being updated to reflect this direction.

## Repository
https://github.com/Rizvan132/social-media-choices-abm