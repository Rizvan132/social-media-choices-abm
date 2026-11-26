

# ODD Protocol — Social Influence and Sustainable Purchasing Behaviour

## 1. Purpose and Patterns

### Purpose

The purpose of this agent-based model is to investigate how social influence within an online social network affects individuals' adoption of sustainable purchasing behaviour.

The model examines whether differences in social influence lead to different levels and patterns of sustainable purchasing adoption.

### Patterns of Interest

- Changes in the proportion of users adopting sustainable purchasing behaviour over time.
- Clusters of users who adopt similar purchasing behaviours.
- Differences in adoption under weak and strong social influence.

## 2. Entities, State Variables and Scales

### Entities

The model consists of individual social media users (agents) connected through an online social network.

### State Variables

Each agent has the following attributes:

| Variable | Description |
|---|---|
| Agent ID | Unique identifier |
| Adoption status | Whether the agent has adopted sustainable purchasing behaviour (yes/no) |
| Personal preference | Individual tendency to choose sustainable products |
| Social influence susceptibility | How strongly the agent responds to connected users |
| Network connections | Other users whose behaviour the agent can observe |

### Scales

The initial model will simulate 100 social media users.

Time is represented by discrete simulation steps. One step represents one opportunity for users to observe their connections and reconsider their purchasing behaviour.

The network is a simplified representation of online social relationships rather than a real social media platform.

## 3. Process Overview and Scheduling (Preliminary)

At each simulation step:

1. Users observe the adoption status of their connected users.
2. Each user evaluates their personal preference and social influence.
3. Users decide whether to adopt sustainable purchasing behaviour.
4. Adoption rates and network patterns are recorded.

The exact decision rules and updating order will be specified during model development.

## Model Status

Preliminary ODD draft. Assumptions and decision rules will be refined following group discussion.
