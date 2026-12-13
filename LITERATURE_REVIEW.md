# Literature Review - Adoption Cascades and Potential Tipping Points

## Paper 1: Watts (2002)

### Reference

Watts, D. J. (2002). A simple model of global cascades on random networks. Proceedings of the National Academy of Sciences, 99(9), 5766–5771.

DOI: https://doi.org/10.1073/pnas.082090499

### Research Purpose

The study investigates the conditions under which small initial disturbances can trigger large-scale cascades in interconnected systems.

### Model Mechanisms

- Agents have two possible states: inactive (0) or active (1).
- Agents observe the proportion of active neighbours.
- Activation occurs when the observed proportion reaches an individual threshold.
- Agents may have different thresholds and numbers of neighbours.
- The network is represented as an undirected random graph.
- A small initial seed triggers the diffusion process.
- Agents update in random, asynchronous order.
- Activation is irreversible.

Source: PDF page 2 (journal page 5767).

### Relevant Parameters

| Parameter | Value in Watts (2002) | Our current model |
|---|---|---|
| Population size | 10,000 in main simulations | 100 |
| Network connectivity | Varied experimentally | Five followed users |
| Adoption threshold | 0.18 in Figure 2 | Decision-score threshold of 0.5 |
| Initial adopters | Single agent in main simulations | Agents with preference >= 0.8 |
| Simulation repetitions | 1,000 in Figure 2 | 30 proposed |
| Threshold heterogeneity | Standard deviations of 0.05 and 0.1 in Figure 4 | Heterogeneous effective peer thresholds |

### Main Findings

- Small initial disturbances can generate large-scale cascades under certain conditions.
- Cascade formation depends on individual thresholds and network connectivity.
- Insufficient network connectivity can prevent cascades from spreading.
- Excessive connectivity can also restrict cascade initiation because individual neighbours have less relative influence.
- Threshold heterogeneity and network heterogeneity can have different effects on cascade formation.

Source: PDF pages 3–6 (journal pages 5768–5771).

### Relevance to Our ABM

The paper provides theoretical support for investigating adoption cascades and potential tipping points through threshold-based interactions.

Our model incorporates similar principles, including binary adoption states, local social interactions, irreversible adoption, and threshold-based decision-making.

However, our decision rule combines individual sustainability preferences and observed peer adoption.

Our adoption decision equation is:

D_i = (1 - alpha) * P_i + alpha * S_i

An agent adopts when:

D_i >= theta

For alpha > 0, the effective peer-adoption threshold can be expressed as:

S_i >= (theta - (1 - alpha) * P_i) / alpha

When 0 < alpha < 1, heterogeneous sustainability preferences generate heterogeneous effective peer-adoption thresholds, despite the shared decision-score threshold.

When alpha = 1, adoption decisions depend entirely on observed peer adoption. When alpha = 0, adoption decisions depend entirely on personal sustainability preferences.

This equation is derived from our own model and is not directly taken from Watts (2002).

### Implications for Our Experimental Design

Based on the concepts examined in the paper, our experiments should consider:

- Final adoption rate.
- Additional adoption beyond initial adopters.
- Probability of a large adoption cascade.
- Maximum adoption increase per simulation step.
- Time required to reach a stable adoption state.
- Distribution of cascade sizes across repeated simulations.

Social influence strength and initial adoption conditions should be investigated as primary experimental factors.

Network connectivity may also be considered in a sensitivity analysis.

### Differences and Limitations

Our model differs from Watts (2002) in the following ways:

- Smaller baseline population.
- Directed rather than undirected network.
- Fixed number of followed users under the baseline configuration.
- Preference-based selection of initial adopters.
- Synchronous rather than asynchronous updating.
- Adoption decisions combining personal preference and peer influence.

Therefore, the theoretical cascade conditions derived by Watts cannot be directly transferred to our model.

The numerical parameter values used in our model are exploratory assumptions rather than empirically calibrated values.

A system-level tipping point has not yet been established in our simulation.




---

## Paper 2: Kaaronen and Strelkovskii (2020)

### Reference

Kaaronen, R. O., & Strelkovskii, N. (2020). Cultural evolution of sustainable behaviors: Pro-environmental tipping points in an agent-based model. One Earth, 2(1), 85–97.

DOI: https://doi.org/10.1016/j.oneear.2020.01.003

### Research Purpose

The study investigates how interactions between individual, social, and environmental factors can generate tipping points in the collective adoption of sustainable behaviours.

The authors particularly examine how changes in environmental action opportunities, referred to as affordances, influence collective behavioural patterns.

### Model Mechanisms

The model incorporates five interconnected processes:

- Environmental affordances influence behaviour.
- Behaviour modifies personal states through individual learning and habituation.
- Personal states influence future behaviour.
- Behaviour modifies environmental affordances through niche construction.
- Social learning transmits behaviour through social networks.

Agents possess two personal states representing their probabilities of engaging with pro-environmental and non-environmental affordances.

The model uses probabilistic behavioural decisions, heterogeneous personal states, and a highly clustered, undirected social network.

Agents update sequentially in random order.

Source: PDF pages 3–5 and 10–11.

### Relevant Parameters

| Parameter | Value in the abstract model |
|---|---|
| Number of agents | 300 |
| Social learning rate | 0.00007 |
| Individual learning rate | 0.00005 |
| Initial mean pro-environmental personal state | 0.5 |
| Initial mean non-environmental personal state | 0.5 |
| Initial pro-environmental affordances | 0 to 1 |
| Pro-environmental niche construction | 0 or 10 |
| Non-environmental niche construction | 0 or 10 |
| Network parameter m0 | 5 |
| Network parameter mu | 0.9 |
| Simulation steps | 2,000 |
| Repetitions per affordance setting in Figure 2 | 30 |

Source: PDF page 4 and Table S3, PDF page 48.

### Main Findings

- Linear changes in environmental affordances can generate nonlinear changes in collective sustainable behaviour.
- The abstract model exhibits a tipping point around an initial pro-environmental affordance proportion of 0.5.
- Social learning and habituation contribute to reinforcing feedback loops.
- Niche construction can accelerate collective behavioural change.
- Strong pro-environmental personal states do not necessarily translate into sustainable behaviour when environmental opportunities are limited.
- The nonlinear effect of affordances remains apparent under global sensitivity analysis.

Source: PDF pages 4–8 and Figure S15, PDF page 43.

### Experimental Design

The authors systematically vary the initial proportion of pro-environmental affordances from 0 to 1 in increments of 0.01.

Each parameter setting is simulated 30 times, producing 3,030 runs for each of the two conditions presented in Figure 2.

The authors also conduct:

- One-factor-at-a-time sensitivity analysis.
- Global sensitivity analysis using Latin hypercube sampling.
- Repeated simulations with different random seeds.
- Comparisons of final behavioural outcomes.
- Analysis of behavioural changes over time.
- Empirical comparison with cycling and driving patterns in Copenhagen.

For global sensitivity analysis, 300 parameter sets are sampled and simulated five times each.

Source: PDF pages 4, 8–9 and 37–43.

### Relevance to Our ABM

The paper provides theoretical and methodological support for investigating nonlinear behavioural diffusion and potential tipping points in sustainable behaviour.

Our model contains a simpler reinforcing feedback mechanism:

1. Agents adopt sustainable purchasing behaviour.
2. Connected non-adopters observe a higher proportion of adopted peers.
3. Their adoption decision scores may increase.
4. Additional agents may reach the adoption threshold.
5. The process repeats during subsequent simulation steps.

This feedback mechanism may generate collective adoption cascades.

However, our model does not include dynamic personal states, individual learning, or environmental affordances.

### Implications for Our Experimental Design

Based on the methodological approach of the study, our experiments should:

- Systematically vary social influence strength.
- Investigate different initial adoption conditions.
- Use multiple random seeds for each parameter setting.
- Compare mean final adoption rates across settings.
- Examine variability in simulation outcomes.
- Compare adoption histories over time.
- Investigate nonlinear changes in collective adoption.
- Conduct sensitivity analysis to assess the robustness of potential tipping points.

A parameter-response curve should be distinguished from an adoption-over-time curve.

The existence of a rapid adoption cascade does not alone establish a system-level tipping point.

### Differences and Limitations

Our model differs from Kaaronen and Strelkovskii (2020) in several respects:

- Our agents represent social media users.
- Our model focuses on sustainable purchasing adoption.
- Our personal sustainability preferences remain fixed.
- Our model uses deterministic threshold-based adoption rather than probabilistic behavioural decisions.
- Our network is directed rather than undirected.
- Our model uses synchronous updating.
- Adoption is irreversible in our model.
- Environmental affordances, habituation, and niche construction are not included.
- Our model is not empirically calibrated or validated.

The social learning parameter in their model is not directly comparable to our social influence parameter.

The reported tipping point around 0.5 concerns the initial proportion of environmental affordances, not the strength of social influence or the initial adoption rate.

Therefore, the numerical findings cannot be directly transferred to our model.

### Potential Improvements to Our Model

The study suggests methodological improvements rather than requiring a complete redesign of our model.

Potential improvements include:

- Finer parameter sweeps.
- More repeated simulation runs.
- Measurement of variability across simulations.
- Sensitivity analysis of initial adoption conditions.
- Investigation of simulation duration and population size.

Environmental affordances and dynamic preferences may be considered future extensions, but are outside the current model scope.




---

## Paper 3: Granovetter (1978)

### Reference

Granovetter, M. (1978). Threshold models of collective behavior. American Journal of Sociology, 83(6), 1420–1443.

DOI: https://doi.org/10.1086/226707

### Research Purpose

The study investigates how individual behavioural thresholds and their distribution within a population influence collective behavioural outcomes.

The central objective is to explain how interactions between individuals with different preferences can produce unexpected and nonlinear collective outcomes.

### Model Mechanisms

The threshold model is based on the following principles:

- Individuals choose between two mutually exclusive behavioural alternatives.
- Individual decisions depend partly on the decisions of other individuals.
- Each individual has a behavioural threshold.
- Individuals participate when the number or proportion of existing participants reaches their threshold.
- Individuals with low thresholds may initiate collective behaviour.
- Individuals with higher thresholds may participate after observing sufficient participation by others.
- Collective outcomes depend on the distribution of individual thresholds.

Source: PDF pages 4–7 (journal pages 1422–1425).

### Relevant Parameters

| Parameter | Value or specification |
|---|---|
| Population size | 100 in illustrative examples |
| Behavioural states | Two mutually exclusive alternatives |
| Individual thresholds | 0 to 99 in the uniform example |
| Threshold distributions | Uniform and normal distributions |
| Mean threshold | 25 in the normal distribution example |
| Critical standard deviation | Approximately 12.2 in Figure 2 |
| Initial participants | One individual in the uniform example |

Source: PDF pages 6–10 (journal pages 1424–1428).

### Illustrative Cascade Example

Granovetter presents a hypothetical population of 100 individuals whose thresholds range from 0 to 99.

An individual with threshold 0 participates independently. This participation activates the individual with threshold 1, followed by individuals with progressively higher thresholds.

The process continues until all 100 individuals participate.

However, replacing the individual with threshold 1 with another individual with threshold 2 prevents the cascade from developing.

Only the initial individual participates because the threshold required to activate the next individuals is not reached.

This example demonstrates how a small change in the distribution of individual thresholds can produce a substantial difference in collective outcomes.

Source: PDF pages 6–7 (journal pages 1424–1425).

### Mathematical Mechanism

Granovetter describes collective participation using the following difference equation:

r(t + 1) = F(r(t))

Where:

- r(t) represents the proportion of individuals participating at time t.
- F represents the cumulative distribution of individual thresholds.
- r(t + 1) represents participation in the following time step.

An equilibrium is reached when:

r(t + 1) = r(t)

Equivalently:

F(r) = r

This represents a stable level of collective participation.

Source: PDF pages 7–9 (journal pages 1425–1427).

### Main Findings

- Collective behaviour depends on the distribution of individual thresholds rather than average preferences alone.
- Small differences in population characteristics can produce substantially different collective outcomes.
- The presence of individuals with sufficiently low thresholds can facilitate behavioural cascades.
- Changes in threshold heterogeneity can produce abrupt transitions in equilibrium outcomes.
- Social relationships can influence how individuals perceive the behaviour of others.
- Collective outcomes cannot necessarily be inferred directly from individual preferences.

Figure 2 illustrates that changing the standard deviation of individual thresholds while keeping their mean constant can produce an abrupt transition in equilibrium participation.

Source: PDF pages 6–12 (journal pages 1424–1430).

### Relevance to Our ABM

The paper provides theoretical support for threshold-based behavioural decisions and the emergence of collective adoption cascades.

Our model incorporates similar principles by representing agents with heterogeneous sustainability preferences and binary adoption states.

Our decision equation is:

D_i = (1 - alpha) * P_i + alpha * S_i

An agent adopts when:

D_i >= theta

For alpha > 0, the effective peer-adoption threshold is:

phi_i = (theta - (1 - alpha) * P_i) / alpha

Under our baseline configuration, alpha = 0.5 and theta = 0.5.

Therefore:

phi_i = 1 - P_i

This means that heterogeneous sustainability preferences create heterogeneous effective peer-adoption thresholds when social influence is greater than zero and less than one.

Agents with stronger sustainability preferences generally require less observed peer adoption to reach their decision threshold under these settings.

This relationship is derived from our own decision equation and is not directly taken from Granovetter (1978).

### Implications for Our Experimental Design

Based on the theoretical concepts examined in the paper, our experiments should investigate:

- Sensitivity to initial adoption conditions.
- Effects of heterogeneous sustainability preferences.
- Differences in final adoption rates across parameter settings.
- Emergence of adoption cascades.
- Potential abrupt changes in collective adoption.
- Time required to reach a stable adoption state.
- Variability in outcomes across repeated simulations.

The paper also suggests that examining average adoption outcomes alone may conceal important differences between individual simulation runs.

Therefore, the distribution and variability of simulation outcomes should also be investigated.

### Differences and Limitations

Our model differs from Granovetter's basic threshold model in several respects:

- Our agents represent social media users making sustainable purchasing decisions.
- Our agents observe a limited number of followed users rather than the entire population.
- Our model combines personal sustainability preferences and peer adoption.
- Our baseline decision threshold is shared across agents.
- Individual effective peer-adoption thresholds emerge from heterogeneous preferences.
- Our agents interact through a directed random network.

Granovetter also examines extensions involving friendship and social structure, whereas our model assigns equal weight to all followed users.

The numerical examples in the paper are illustrative and cannot be directly interpreted as empirical estimates of sustainable purchasing behaviour.

The critical standard deviation identified in Figure 2 is specific to the threshold distribution used in that example.

### Potential Improvements to Our Model

The paper suggests the following potential improvements:

- Investigate different initial adoption levels.
- Examine sensitivity to the distribution of personal sustainability preferences.
- Measure adoption outcomes across repeated simulations.
- Identify conditions under which behavioural cascades fail to develop.
- Examine potential nonlinear transitions across parameter settings.
- Measure the number of simulation steps required for adoption to stabilize.

A separate individual threshold variable is not essential for the current model because heterogeneous effective thresholds already emerge from the existing adoption decision equation when 0 < alpha < 1.




---

## Paper 4: Arce Salazar et al. (2013)

### Reference

Arce Salazar, H., Oerlemans, L., & van Stroe-Biezen, S. (2013). Social influence on sustainable consumption: Evidence from a behavioural experiment. International Journal of Consumer Studies, 37(2), 172–180.

DOI: https://doi.org/10.1111/j.1470-6431.2012.01110.x

### Research Purpose

The study investigates whether social groups influence individual purchasing decisions involving sustainable products.

The authors distinguish between two forms of social influence: herd behaviour and social learning.

The study examines whether information about peers' purchasing choices and product evaluations affects the likelihood of selecting sustainable products instead of conventional alternatives.

### Theoretical Mechanisms

The study distinguishes between two mechanisms of social influence:

**Herd behaviour:**

Individuals adjust their purchasing decisions in response to the observed choices of other individuals.

**Social learning:**

Individuals learn from the experiences, evaluations, and information provided by others, potentially modifying their beliefs, preferences, and behaviour.

The authors also consider the influence of different social groups, including colleagues, family members, and friends.

Source: PDF pages 2–3 (journal pages 173–174).

### Research Methodology

The authors conduct a behavioural experiment involving a choice between sustainable and conventional chocolate.

Participants receive points through a matching game and subsequently exchange these points for products.

The sustainable product costs 10 points, while the conventional product costs 5 points.

Participants are divided into three experimental groups:

- Group I: No external social information.
- Group II: Information that 70% of their colleagues selected the sustainable product.
- Group III: Information about colleagues' purchasing choices combined with a positive product evaluation of four out of five stars.

The experiment is followed by a survey containing control variables.

The authors analyse the results using ANOVA and binary logistic regression.

Source: PDF pages 4–6 (journal pages 175–177).

### Relevant Parameters and Empirical Data

| Parameter | Value |
|---|---|
| Total participants | 135 |
| Valid observations | 132 |
| Average participant age | 28 |
| Student participants | 66% |
| Group I sample size | 51 |
| Group II sample size | 42 |
| Group III sample size | 39 |
| Reported peer choice of sustainable products | 70% |
| Peer product evaluation | 4 out of 5 stars |
| Sustainable product cost | 10 points |
| Conventional product cost | 5 points |
| Individual available resources | 10 or 20 points |

Source: PDF page 4 (journal page 175).

### Main Findings

The experimental results demonstrate that information about peers' choices can influence sustainable purchasing behaviour.

| Experimental group | Sustainable product choice |
|---|---|
| Group I: No information | 41% |
| Group II: Peer choice information | 60% |
| Group III: Peer choice and product evaluation | 41% |

The proportion of participants selecting the sustainable product increased by 19 percentage points between Group I and Group II.

The difference associated with Group II was statistically significant at the 5% level (p = 0.049).

Providing additional information about peers' product evaluations did not produce a significant increase in sustainable product choice.

Source: Table 3, PDF page 5 (journal page 176).

### Logistic Regression Results

| Variable | Odds ratio | p-value |
|---|---|---|
| Group II: Peer choice information | 3.335 | 0.030 |
| Group III: Peer choice and evaluation | 2.816 | 0.107 |
| Family and friends information | 4.465 | 0.008 |
| Available resources | 1.152 | 0.041 |
| Education | 1.240 | 0.076 |
| Previous shopping habits | 1.027 | 0.060 |

The regression results support the relevance of peer choice information to sustainable purchasing decisions.

The results also indicate that information from family and friends is associated with sustainable product choice.

However, the experimental treatment combining peer choices and product evaluations is not statistically significant.

Source: Table 4, PDF page 6 (journal page 177).

### Relevance to Our ABM

The paper provides empirical support for incorporating social influence into an agent-based model of sustainable purchasing behaviour.

Our model incorporates the following related mechanisms:

- Agents make binary adoption decisions.
- Agents possess heterogeneous sustainability preferences.
- Agents observe the adoption status of connected users.
- Observed peer adoption contributes to individual adoption decisions.
- Social influence may contribute to collective behavioural diffusion.

Our decision equation combines personal sustainability preferences and observed peer adoption:

D_i = (1 - alpha) * P_i + alpha * S_i

Where:

- D_i represents the individual adoption decision score.
- P_i represents personal sustainability preference.
- S_i represents the proportion of followed users who have adopted.
- alpha represents the relative weight assigned to social influence.

The empirical findings support the general inclusion of peer behaviour in purchasing decisions.

However, the specific mathematical form and parameter values of our decision equation are modelling assumptions rather than estimates obtained from this study.

### Herd Behaviour and Social Learning in Our Model

Our current model is more closely related to choice-based peer influence or herd-like behaviour because agents observe the adoption choices of connected users.

The model does not explicitly represent product evaluations, information exchange, changes in personal beliefs, or individual learning.

Therefore, the model does not implement the complete social learning mechanism described by Arce Salazar et al. (2013).

### Implications for Our Experimental Design

Based on the findings of the study, our experiments should investigate:

- Adoption without social influence.
- Adoption under different social influence strengths.
- Differences in final adoption rates across social influence settings.
- Effects of individual sustainability preferences.
- Variability in adoption outcomes across repeated simulations.
- Potential nonlinear responses to increasing social influence.

A zero-social-influence control scenario should be included to distinguish adoption driven by personal preferences from outcomes influenced by peer behaviour.

The findings also suggest that stronger social influence should not automatically be assumed to increase sustainable adoption under every model configuration.

### Empirical Reference and Parameter Calibration

The reported sustainable product choice percentages of 41% and 60% provide empirical context for the potential relevance of peer influence.

However, these percentages cannot be directly interpreted as initial adoption rates, equilibrium adoption rates, or system-level tipping points.

Similarly, the odds ratio of 3.335 cannot be directly converted into the social influence weight used in our model.

The 70% peer choice information was an experimental treatment rather than an empirically identified adoption threshold.

Therefore, the numerical findings support the relevance of our research question but do not directly calibrate our model parameters.

### Differences and Limitations

Our model differs from Arce Salazar et al. (2013) in several respects:

- Their study uses a behavioural experiment involving real participants.
- Our study uses an exploratory agent-based simulation.
- Their experiment examines a specific sustainable product.
- Our model represents sustainable purchasing adoption more generally.
- Their study includes different social groups, product prices, and resource constraints.
- Our model assigns equal importance to followed users.
- Their study examines product choice in an experimental setting.
- Our model investigates collective diffusion over multiple simulation steps.

The authors acknowledge limitations related to sample size, the selected social information, and the particular social groups used in the experiment.

The study does not directly investigate online adoption cascades or establish a system-level tipping point.

### Potential Improvements to Our Model

The study suggests the following potential improvements:

- Include a zero-social-influence control scenario.
- Investigate different levels of social influence.
- Compare adoption outcomes under identical initial conditions.
- Examine whether peer influence produces additional adoption beyond preference-driven adoption.
- Consider heterogeneous social influence susceptibility in future sensitivity analysis.

Product prices, individual resource constraints, weighted social relationships, and dynamic social learning may be considered future extensions but are outside the current model scope.





---

## Paper 5: Xu et al. (2026)

### Reference

Xu, W., Harris, I., Li, J., Wells, P., & Foxall, G. (2026). Influence of consumer attitudes and social interactions in electric vehicle purchasing: Integrating agent-based modelling and machine learning. IMA Journal of Management Mathematics, 37(2), 533–561.

DOI: https://doi.org/10.1093/imaman/dpaf019

Note: The article was published online in 2025 and subsequently appeared in the April 2026 journal issue. The PDF page references below refer to the 29-page advance-publication version.

### Research Purpose

The study investigates the relationship between consumer attitudes, individual characteristics, and social interactions in the context of electric vehicle purchasing.

The authors develop an integrated framework combining agent-based modelling and supervised machine learning to simulate consumer attitudes and evaluate individual decision-making rules.

### Theoretical Foundations

The study draws on three relevant theoretical perspectives:

- Theory of Planned Behaviour.
- Social Influence Theory.
- Diffusion of Innovations Theory.

These perspectives explain how individual beliefs, attitudes, social norms, and interactions contribute to consumer decision-making and innovation adoption.

The authors emphasize the importance of distinguishing consumer attitudes, behavioural intentions, and actual behaviour.

Source: PDF pages 2–4.

### Research Methodology

The authors combine empirical survey data, agent-based modelling, and supervised machine learning.

The empirical data are obtained from the Opinions and Lifestyle Survey concerning public attitudes towards electric vehicles in Great Britain in 2014 and 2015.

Consumer agents are initialized using individual characteristics derived from survey respondents.

The agent-based model synthesizes social interactions that are not directly available in the primary survey dataset.

Machine learning is used to classify consumer attitudes, evaluate decision-making rules, and optimize social interaction parameters.

Source: PDF pages 5–12.

### Agent Attributes and Model Mechanisms

Agents possess heterogeneous characteristics, including:

- Age.
- Gender.
- Education.
- Car ownership.
- Consumer beliefs.

The model incorporates two main interaction mechanisms.

**Discussions with Friends (DF):**

Agents interact with connected friends and may modify their attitudes based on social information.

**Observation of Electric Vehicles on Roads (OR):**

Agents may modify their attitudes in response to observing electric vehicles in their residential environment.

The social network is distance-based and uses bidirectional connections.

Social interaction probabilities determine whether an agent is affected by an interaction.

Source: PDF pages 8–11.

### Relevant Parameters and Empirical Data

| Parameter | Value |
|---|---|
| Total survey responses | 1,996 |
| Valid responses in 2014 | 900 |
| Valid responses in 2015 | 943 |
| Simulated agents in 2014 | 3,600 |
| Simulated agents in 2015 | 3,772 |
| Positive EV attitudes in 2014 | 19.6% |
| Positive EV attitudes in 2015 | 19.9% |
| Feature variables | 66 |
| Replications for Figure 3 | 30 |
| Parameter combinations in the OR experiment | 15,625 |
| Simulation platform | AnyLogic |

Source: PDF pages 5–6 and 14–17.

### Initial Social Interaction Probabilities

| Consumer attitude group | DF probability | OR probability |
|---|---|---|
| Would consider buying EVs | 0.283 | 0.127 |
| Might consider buying EVs | 0.247 | 0.093 |
| Would not consider buying EVs | 0.204 | 0.057 |

The initial probabilities are derived from survey findings reported by Krupa et al. (2014).

The authors subsequently evaluate and optimize these values through parameter variation experiments.

These values represent the probability of being influenced by social or environmental interactions rather than the relative weight of social influence in a purchasing decision.

Source: Table 1, PDF page 10.

### Mathematical Mechanisms

The authors represent individual agents using heterogeneous characteristics:

A_i = [age_i, gender_i, education_i, carownership_i, beliefs_i]

Social connections are established when the distance between two agents satisfies:

d(A_i, A_j) <= d_max

The influence of discussions with friends on individual attitudes is expressed as:

Attitude_DF = f(alpha_DF, Attitude_prev, friends_attitudes)

Where:

- alpha_DF represents the strength of influence from friends.
- Attitude_prev represents the previous attitude of an agent.
- friends_attitudes represents the aggregated attitudes of connected friends.
- Attitude_DF represents the resulting attitude after social interaction.

The likelihood of an agent being affected by discussions with friends is represented using a random draw:

uniform(0, 1) < DFprobability

The condition determines whether the social interaction influences the agent.

An analogous mechanism is used for the observation of electric vehicles on roads.

Source: Equations 9–14, PDF pages 8–10.

### Experimental Design

The authors conduct systematic parameter variation experiments to evaluate and optimize the social interaction mechanisms.

Each of six consumer attitude categories is assigned five possible parameter values.

The values range from zero to twice the corresponding initial interaction probability.

For discussions with friends, the tested parameter ranges are:

| Consumer categories | Parameter range | Increment |
|---|---|---|
| Categories 1 and 2 | 0 to 0.566 | 0.1415 |
| Categories 3 and 4 | 0 to 0.494 | 0.1235 |
| Categories 5 and 6 | 0 to 0.408 | 0.1020 |

The full factorial design with six parameters and five values per parameter produces:

5^6 = 15,625 parameter combinations.

The authors use sensitivity, specificity, and G-mean to evaluate model classification performance.

Source: PDF pages 16–19, Tables 4–7.

### Main Findings

- Consumer heterogeneity is important for representing attitudes towards sustainable innovations.
- Individual beliefs and socioeconomic characteristics contribute to differences in consumer attitudes.
- Social interactions with friends and environmental exposure can influence consumer attitudes.
- Different social interaction mechanisms affect model performance in different ways.
- Parameter variation experiments help identify suitable parameter configurations.
- Individual-level validation is important because aggregate model outcomes may conceal prediction errors.

The optimized decision-making rule incorporating observation of electric vehicles achieves:

| Performance measure | Value |
|---|---|
| Sensitivity | 71.54% |
| Specificity | 64.92% |
| G-mean | 68.15% |

These results refer to the classification of consumer attitudes using the 2014 dataset rather than actual purchasing adoption.

Source: PDF pages 13–21.

### Relevance to Our ABM

The paper provides theoretical and methodological support for combining heterogeneous individual characteristics with social interactions in an agent-based model of consumer behaviour.

Our model incorporates related principles:

- Agents possess heterogeneous sustainability preferences.
- Agents are connected through a social network.
- Agents observe the adoption behaviour of connected users.
- Individual decisions depend on personal preferences and social influence.
- Collective outcomes emerge from individual-level interactions.

Our decision equation is:

D_i = (1 - alpha) * P_i + alpha * S_i

Where:

- P_i represents personal sustainability preference.
- S_i represents the proportion of followed users who have adopted.
- alpha represents the relative weight assigned to social influence.

The social interaction function presented by Xu et al. (2026) provides conceptual support for combining individual characteristics and peer information.

However, the exact mathematical form of our decision equation is our own modelling assumption and is not directly derived from their study.

### Implications for Our Experimental Design

Based on the methodological approach of Xu et al. (2026), our experiments should consider:

- Systematic variation of social influence strength.
- Multiple parameter combinations.
- Repeated simulations using different random seeds.
- Comparison with a zero-social-influence control scenario.
- Examination of individual-level decision rules.
- Sensitivity analysis of model assumptions.
- Comparison of collective adoption outcomes across parameter settings.

The systematic parameter variation approach is particularly relevant to identifying conditions associated with adoption cascades and potential tipping points.

However, our primary experimental objective is to investigate collective diffusion rather than optimize attitude-classification accuracy.

### Parameter Calibration

Xu et al. (2026) use empirical data and parameter optimization to evaluate their agent-based model.

Our model does not currently use empirical survey data for parameter calibration.

The interaction probabilities reported in the study cannot be directly transferred to our social influence weight because the parameters have different mathematical meanings.

Similarly, the reported proportions of consumers with positive EV attitudes cannot be interpreted as initial sustainable purchasing adoption rates.

Therefore, the numerical findings support the relevance of social interactions but do not establish numerical parameter values for our model.

### Differences and Limitations

Our model differs from Xu et al. (2026) in several respects:

- Their model examines consumer attitudes towards electric vehicles.
- Our model examines sustainable purchasing adoption.
- Their agent characteristics are based on empirical survey data.
- Our agents have randomly generated sustainability preferences.
- Their model uses distance-based bidirectional social connections.
- Our model uses directed random social connections.
- Their model incorporates probabilistic attitude changes.
- Our model uses deterministic threshold-based adoption decisions.
- Their model includes machine learning and empirical validation.
- Our model is an exploratory theory-informed simulation.

Their model does not directly investigate online purchasing adoption cascades or establish a system-level tipping point.

The authors also acknowledge limitations regarding geographical generalizability and the distinction between attitudes, intentions, and behaviour.

### Potential Improvements to Our Model

The study suggests the following potential improvements:

- Conduct finer parameter sweeps.
- Examine multiple combinations of social influence and initial adoption conditions.
- Increase the number of repeated simulation runs.
- Compare individual-level and population-level model behaviour.
- Conduct sensitivity analysis of agent heterogeneity and network structure.
- Document the justification and limitations of each model parameter.

Machine learning, additional demographic variables, and empirical parameter optimization are outside the current project scope but may be considered in future research.




---

## Paper 6: Wiedermann et al. (2020)

### Reference

Wiedermann, M., Smith, E. K., Heitzig, J., & Donges, J. F. (2020). A network-based microfoundation of Granovetter's threshold model for social tipping. Scientific Reports, 10, 11202.

DOI: https://doi.org/10.1038/s41598-020-67102-6

### Research Purpose

The study extends Granovetter's threshold model of collective behaviour to investigate how individual preferences and local social interactions can generate social tipping processes.

The authors address limitations of the original threshold model by introducing different categories of individuals and deriving emergent threshold distributions from microscopic network interactions.

The study examines how a relatively small initiating minority can trigger substantial changes in collective behaviour under particular conditions.

### Theoretical Foundations

The study builds upon:

- Granovetter's threshold model of collective behaviour.
- Network cascade mechanisms developed by Watts.
- Complex social contagion.
- Individual behavioural preferences and social norms.
- Nonlinear system dynamics and bifurcation theory.

The authors distinguish individual preferences from the social influences resulting from an individual's position within a network.

Source: PDF pages 1–3.

### Population Classification

The authors divide the population into three groups:

| Agent category | Symbol | Description |
|---|---|---|
| Certainly active individuals | A | Individuals who participate independently of social influence |
| Contingently active individuals | C | Individuals who participate when sufficient social influence is present |
| Certainly inactive individuals | N - P | Individuals who do not participate under the specified conditions |

The potentially active population is defined as:

P = A + C

Where N represents the total population.

The population classification allows the model to produce intermediate collective participation levels rather than necessarily predicting zero or complete participation.

Source: PDF page 4.

### Model Mechanisms

The microscopic network model incorporates the following mechanisms:

- Individuals are represented as nodes in a random social network.
- Agents possess binary activation states.
- A subset of agents is classified as potentially active.
- Certainly active agents are randomly selected from the potentially active population.
- Contingent agents observe their immediate social neighbours.
- Contingent agents become active when the proportion of active neighbours exceeds their threshold fraction.
- Agents update their activation states synchronously.
- Activation is irreversible during the microscopic cascade simulation.
- The simulation terminates when no additional agents become active.

Source: PDF pages 4 and 8.

### Relevant Parameters

| Parameter | Symbol | Value or specification |
|---|---|---|
| Population size | N | 100,000 |
| Average network degree | K | 10, as reported |
| Linking probability | lambda | 0.00009 |
| Individual threshold fraction | rho | 0.2, 0.5, and 0.8 |
| Potentially active proportion | p | 0.56 and 1 in Figure 2 |
| Certainly active proportion | a | Varied experimentally |
| Certainly active individuals | A | Varied logarithmically between 1 and N |
| Potentially active individuals | P | Varied logarithmically between A and N |
| Network replications | n | 100 per parameter setting |
| Updating mechanism | - | Synchronous |
| Termination condition | - | No newly activated agents |
| Network topology | - | Erdos-Renyi random network |

Source: PDF pages 4 and 8.

Note: The reported population size and linking probability imply an expected network degree of approximately 9 rather than the reported value of 10. The values above are retained as stated in the original article.

### Mathematical Mechanisms

The authors extend Granovetter's threshold equation as follows:

R(t + 1) = A + C * F(R(t))

Where:

- R(t) represents the number of active individuals at time t.
- A represents certainly active individuals.
- C represents contingently active individuals.
- F represents the cumulative distribution of emergent thresholds.

The contingent population is:

C = P - A

In normalized form:

r(t + 1) = a + (p - a) * F(r(t))

Where:

- r(t) = R(t) / N
- a = A / N
- p = P / N

The equilibrium condition is:

r* = a + (p - a) * F(r*)

The equilibrium participation proportion is bounded by the certainly active and potentially active proportions.

In the microscopic network model, a contingent agent becomes active when the proportion of active neighbours exceeds the threshold fraction rho.

Source: PDF pages 4–6.

### Experimental Design

The authors systematically vary the number of certainly active and potentially active individuals.

For each parameter combination and threshold fraction, an ensemble of 100 random networks is generated.

The authors compare collective activation outcomes for different population compositions and threshold fractions.

The microscopic simulations are used to estimate emergent threshold distributions.

An analytical approximation is subsequently employed to examine stable and unstable equilibria, bifurcation behaviour, and hysteresis.

Source: PDF pages 4–8.

### Main Findings

- Small initiating minorities can generate large-scale adoption cascades under particular conditions.
- Cascade formation depends on the proportion of certainly active individuals, the potentially active population, and the individual threshold fraction.
- A larger potentially active population can reduce the initiating minority required for a cascade.
- High individual threshold fractions can suppress cascade formation.
- Broad distributions of emergent macroscopic thresholds can arise even when individuals share a common microscopic threshold fraction.
- Individual positions within a network can influence emergent threshold behaviour.
- The analytical model exhibits saddle-node bifurcations, bistability, hysteresis, and cusp bifurcation under particular conditions.

Source: PDF pages 4–7.

### Cascade Results

Figure 2 compares two potentially active population settings: p = 0.56 and p = 1.

| Potentially active proportion | Threshold fraction | Observed outcome |
|---|---|---|
| 0.56 | 0.2 | Large cascade becomes possible around an initial active proportion of 0.05 |
| 0.56 | 0.5 | Large cascade suppressed |
| 0.56 | 0.8 | Large cascade suppressed |
| 1.0 | 0.2 | Large cascades possible with smaller initiating minorities |
| 1.0 | 0.5 | Large cascades possible |
| 1.0 | 0.8 | No abrupt transition observed |

The results demonstrate that the critical size of an initiating minority depends on the underlying population and threshold conditions.

The reported numerical transition values are specific to the authors' model configuration and should not be directly transferred to our ABM.

Source: Figure 2, PDF page 5.

### Social Tipping Points and Nonlinear Dynamics

The study identifies social tipping as a process in which relatively small changes in model parameters can generate substantial changes in collective equilibrium outcomes.

The analytical approximation identifies several related mechanisms.

**Saddle-node bifurcation:**

A stable equilibrium disappears when a parameter crosses a critical value, potentially causing the system to transition abruptly to another stable state.

**Bistability:**

Two stable collective outcomes can exist under the same parameter configuration.

**Hysteresis:**

The collective outcome depends on the system's history. Reversing a parameter change does not necessarily immediately restore the previous collective state.

**Cusp bifurcation:**

A critical boundary separates parameter regions with smooth collective responses from regions where abrupt transitions and bistability can occur.

Source: PDF pages 6–7, Figure 4.

### Relevance to Our ABM

The paper provides theoretical and methodological support for investigating adoption cascades and potential tipping points in an online social network.

Our model incorporates related principles:

- Binary adoption states.
- Heterogeneous individual preferences.
- Local network interactions.
- Threshold-based adoption decisions.
- Reinforcing social feedback.
- Synchronous updating.
- Irreversible adoption.

Our adoption decision equation is:

D_i = (1 - alpha) * P_i + alpha * S_i

Where:

- P_i represents personal sustainability preference.
- S_i represents the proportion of followed users who have adopted.
- alpha represents the relative weight assigned to social influence.

For alpha > 0, an agent's effective peer-adoption threshold is:

phi_i = (theta - (1 - alpha) * P_i) / alpha

The effective threshold represents the minimum proportion of adopted peers required for a non-adopting agent to reach the decision threshold.

When 0 < alpha < 1, heterogeneous sustainability preferences produce heterogeneous effective peer-adoption thresholds.

Depending on the parameter configuration, our decision rule may produce agents who can adopt independently, agents who require peer influence, and agents who cannot adopt through the decision rule even when all their peers have adopted.

However, our model does not explicitly classify agents into certainly active, contingent, and certainly inactive populations.

The initial adopters in our model are selected separately according to their sustainability preferences.

### Implications for Our Experimental Design

Based on the concepts and methods examined by Wiedermann et al. (2020), our experiments should investigate:

- Different initial adoption conditions.
- Different strengths of social influence.
- Multiple parameter combinations.
- Cascade magnitude beyond initial adoption.
- Adoption speed across simulation steps.
- Time required to reach a stable adoption state.
- Variability of final adoption across repeated simulations.
- Probability of large adoption cascades.
- Potential abrupt changes in final adoption across nearby parameter settings.
- Sensitivity to network connectivity and population size.

The relationship between initial adoption conditions and final adoption is particularly important for investigating whether a small increase in initial adopters can trigger a substantial collective response.

The selection of initial adopters should be documented because preference-based and random initial adoption strategies can produce different cascade outcomes.

### Potential Tipping-Point Identification

For our exploratory ABM, a potential tipping-like transition may be investigated by examining whether small changes in a control parameter produce substantial and reproducible changes in final adoption.

The analysis should include:

- Systematic parameter sweeps.
- Multiple random seeds.
- Comparison of neighbouring parameter settings.
- Measurement of outcome variability.
- Finer parameter intervals around apparent transitions.
- Sensitivity analysis using different population sizes and network conditions.
- Comparison with a zero-social-influence control scenario.

These criteria are proposed for our project and are informed by the paper. They are not a formal tipping-point detection procedure reproduced from Wiedermann et al. (2020).

A rapid increase in adoption over simulation time does not alone demonstrate a system-level tipping point.

Similarly, abrupt changes across parameter settings may arise from discrete decision thresholds or finite population effects.

Therefore, the existence of a genuine bifurcation cannot be established solely through observing a steep parameter-response curve.

### Differences and Limitations

Our model differs from Wiedermann et al. (2020) in several respects:

- Our model represents sustainable purchasing adoption among social media users.
- Our baseline population consists of 100 agents rather than 100,000.
- Our network is directed, with a fixed number of followed users.
- Their microscopic model uses an Erdos-Renyi random network.
- Our initial adopters are selected according to sustainability preferences.
- Their certainly active individuals are randomly selected from the potentially active population.
- Our decision rule combines personal preference and observed peer adoption.
- Their model uses an explicit population classification and a common microscopic threshold fraction.
- Our model terminates after a predefined number of simulation steps.
- Their microscopic cascade model terminates when no new activation occurs.

The authors demonstrate bifurcation and hysteresis through an analytical refinement of their network cascade model.

Our model does not currently implement a reversible adoption mechanism or formal bifurcation analysis.

Because adoption is irreversible in our model, persistence of adoption cannot alone be interpreted as evidence of hysteresis.

Their numerical tipping thresholds cannot be directly transferred to our sustainable purchasing model.

### Potential Improvements to Our Model

The paper suggests the following potential improvements:

- Introduce an adjustable initial adoption parameter.
- Compare preference-based and random initial adoption strategies.
- Introduce adjustable network connectivity for sensitivity analysis.
- Conduct systematic parameter sweeps.
- Increase the number of repeated simulation runs.
- Measure cascade magnitude and adoption speed.
- Detect when collective adoption reaches a stable state.
- Examine the robustness of potential abrupt transitions.
- Consider a certainly inactive agent group as an optional future extension.

The introduction of explicit population classes, reversible adoption, and formal bifurcation analysis is not essential for the current exploratory project.

The primary objective remains to investigate the conditions associated with adoption cascades and potential tipping-like transitions rather than assume that social tipping necessarily occurs.




---

## Paper 7: Grimm et al. (2020)

### Reference

Grimm, V., Railsback, S. F., Vincenot, C. E., Berger, U., Gallagher, C., DeAngelis, D. L., Edmonds, B., Ge, J., Giske, J., Groeneveld, J., Johnston, A. S. A., Milles, A., Nabe-Nielsen, J., Polhill, J. G., Radchuk, V., Rohwäder, M. S., Stillman, R. A., Thiele, J. C., & Ayllón, D. (2020). The ODD protocol for describing agent-based and other simulation models: A second update to improve clarity, replication, and structural realism. Journal of Artificial Societies and Social Simulation, 23(2), 7.

DOI: https://doi.org/10.18564/jasss.4259

### Research Purpose

The article presents the second update of the Overview, Design concepts and Details (ODD) protocol for describing agent-based and other simulation models.

The authors address limitations in existing model documentation and propose improvements to model clarity, reproducibility, design rationale, and evaluation.

The article provides methodological guidance rather than a specific empirical or behavioural simulation model.

### ODD Protocol Structure

The ODD protocol consists of seven standardized elements.

| Element | Description |
|---|---|
| 1. Purpose and patterns | Model purpose and patterns used to evaluate its suitability |
| 2. Entities, state variables and scales | Model entities, their attributes, and temporal and spatial scales |
| 3. Process overview and scheduling | Processes, execution order, and timing of state updates |
| 4. Design concepts | Fundamental concepts underlying the model design |
| 5. Initialization | Initial population, state variables, and model conditions |
| 6. Input data | External data used to drive model dynamics |
| 7. Submodels | Detailed descriptions of model processes, equations, and algorithms |

The seven elements and their numbering should be retained to maintain consistency with the standardized protocol.

Source: Figure 1 and Sections 1.3–1.4, PDF pages 2–3.

### Design Concepts

The ODD protocol identifies eleven design concepts relevant to agent-based models:

- Basic principles.
- Emergence.
- Adaptation.
- Objectives.
- Learning.
- Prediction.
- Sensing.
- Interaction.
- Stochasticity.
- Collectives.
- Observation.

Design concepts that are not applicable to a particular model may be omitted.

Source: Figure 1, PDF page 2.

### Main Methodological Recommendations

The article emphasizes the following principles:

- Describe the actual implementation of the model rather than only its conceptual representation.
- Provide sufficient detail to enable independent model reimplementation.
- Explain the rationale underlying important model design decisions.
- Document the sources and justification of parameter values.
- Include relevant equations and algorithms.
- Maintain consistency between the model specification and computer code.
- Use relevant and testable patterns to evaluate model suitability.
- Document simulation experiments separately from the model specification.
- Report relevant patterns that the model fails to reproduce.

Source: PDF pages 5–14.

### Model Design Rationale

The authors recommend explaining why particular model mechanisms, entities, parameters, and assumptions were selected.

Parameter values may originate from:

- Published literature.
- Empirical observations.
- Data analysis.
- Parameter calibration.
- Explicit modelling assumptions.

The rationale should be documented to improve model transparency and credibility.

The authors also encourage testing individual submodels to evaluate whether their behaviour is reasonable under the conditions encountered within the complete model.

Source: Sections 3.6–3.8 and 4.3–4.4, PDF pages 5 and 8–10.

### Pattern-Oriented Modelling

Pattern-oriented modelling is an approach that uses relevant patterns to guide model design, evaluation, and parameterization.

The authors recommend identifying patterns in the first ODD element, Purpose and patterns.

Patterns may be obtained from empirical observations, published literature, or general theoretical expectations in models that do not represent a specific empirical system.

Patterns should be relevant to the model purpose and sufficiently defined to permit evaluation.

The authors emphasize that patterns which the model consistently fails to reproduce should also be reported.

Source: Sections 3.17–3.19 and 4.23–4.24, PDF pages 7 and 12–13.

### Relevance to Our ABM

The ODD protocol provides the methodological foundation for documenting our agent-based model of sustainable purchasing behaviour.

Our model aims to investigate the conditions associated with adoption cascades and potential tipping-like transitions within a simplified online social network.

The general purpose of our model is theoretical exploration and understanding rather than empirical prediction.

The literature provides several patterns relevant to our model.

| Literature-supported pattern | Supporting literature |
|---|---|
| Small initiating minorities can generate large cascades under particular conditions | Watts (2002); Wiedermann et al. (2020) |
| Individual threshold heterogeneity influences collective outcomes | Granovetter (1978) |
| Collective sustainable behaviour can respond nonlinearly to changing conditions | Kaaronen and Strelkovskii (2020) |
| Information about peer choices can influence sustainable purchasing | Arce Salazar et al. (2013) |
| Consumer heterogeneity and social interactions influence consumer attitudes | Xu et al. (2026) |

These patterns provide qualitative guidance for evaluating the behaviour of our model.

They do not constitute direct empirical validation of our simulation.

### Application of Design Concepts to Our ABM

| Design concept | Application to our current model |
|---|---|
| Basic principles | Threshold-based decision-making and social influence |
| Emergence | Collective adoption patterns emerge from individual decisions |
| Adaptation | Non-adopters may change their adoption status in response to social conditions |
| Objectives | No explicit individual optimization objective |
| Learning | Not implemented |
| Prediction | Not implemented |
| Sensing | Agents observe the adoption status of followed users |
| Interaction | Individual adoption decisions depend partly on peer behaviour |
| Stochasticity | Random initialization of preferences and network connections |
| Collectives | No explicit collective entities |
| Observation | Initial adoption, final adoption, and adoption history |

Personal sustainability preferences remain fixed throughout each simulation.

Adoption decisions are deterministic given the initialized population, network structure, and parameter settings.

### Linking ODD to Python Code

The authors recommend connecting model documentation to the corresponding computer implementation through consistent naming conventions, code comments, and references to relevant files, functions, or algorithms.

Our current implementation can be linked to the ODD as follows:

| Model component | Python implementation |
|---|---|
| Agent definition | SocialMediaUser |
| Simulation function | run_simulation() |
| Population initialization | simulation_users |
| Network formation | simulation_connections |
| Initial adoption | sustainable_preference >= 0.8 |
| Peer observation | followed_users |
| Peer adoption calculation | peer_adoption |
| Individual decision mechanism | decision_score |
| Adoption criterion | decision_threshold |
| Synchronous updating | new_adopters |
| Observation | adoption_history |
| Final model output | Returned results dictionary |

These references should be updated whenever the model implementation changes.

Source: Sections 4.19–4.22, PDF page 12.

### Parameter Justification

The numerical parameters of our current model are exploratory modelling assumptions.

| Parameter | Baseline value | Rationale |
|---|---|---|
| Population size | 100 | Simplified exploratory population |
| Social influence strength | 0.5 | Equal baseline weighting of personal preference and peer adoption |
| Decision threshold | 0.5 | Exploratory adoption criterion |
| Initial adoption preference threshold | 0.8 | Approximately 20% initial adoption in expectation |
| Connections per agent | 5 | Simplified local social interactions |
| Simulation steps | 20 | Preliminary observation period |
| Random seed | 42 | Reproducible baseline simulation |
| Preference distribution | Uniform between 0 and 1 | Simplified representation of individual heterogeneity |

The literature supports the general inclusion of threshold-based decisions, heterogeneous preferences, and social interactions.

However, these numerical parameter values have not been empirically calibrated.

Their influence on simulation outcomes should be examined through parameter variation and sensitivity analysis.

### Submodel Documentation

Following the ODD recommendations, our model documentation should clearly explain the following processes:

- Agent initialization.
- Social network formation.
- Initial adoption selection.
- Peer adoption calculation.
- Individual adoption decision.
- Synchronous adoption-state updating.
- Aggregate observation and simulation output.

For each process, the documentation should identify relevant variables, parameters, equations, algorithms, and updating rules.

The documented processes must correspond to the actual Python implementation.

Proposed extensions should be distinguished from already implemented model mechanisms.

### Documentation of Simulation Experiments

Grimm et al. distinguish model description from the description of simulation experiments.

The ODD describes the model used to conduct experiments.

The experimental documentation explains how the model is used to investigate the research question.

For our project, a separate experimental specification should include:

- Experimental objectives.
- Independent and dependent variables.
- Baseline parameter settings.
- Parameter ranges and increments.
- Initial adoption scenarios.
- Random seed selection.
- Number of repeated simulations.
- Control scenarios.
- Output measures.
- Sensitivity analysis.
- Statistical analysis and visualization procedures.
- Criteria for identifying potential tipping-like transitions.

Source: Sections 5.6–5.8, PDF page 14.

### Implications for Our Project

The methodological recommendations support the following improvements:

- Maintain the standardized seven-element ODD structure.
- Ensure consistency between ODD.md and model.py.
- Provide detailed descriptions of individual submodels.
- Justify important model assumptions using the literature.
- Clearly identify exploratory parameter values.
- Distinguish implemented mechanisms from planned extensions.
- Define patterns used to evaluate model suitability.
- Maintain separate documentation for simulation experiments.
- Record software versions and reproducibility information.
- Develop a visual representation of the model structure.
- Report limitations and unexpected simulation outcomes.

### Differences and Limitations

Grimm et al. (2020) provide a documentation and model-design framework rather than an empirical model of sustainable purchasing behaviour.

The article does not provide numerical estimates for social influence strength, initial adoption rates, network connectivity, or adoption thresholds.

Following the ODD protocol improves transparency and facilitates reproducibility, but does not independently establish the empirical validity of our model.

Further model verification, repeated simulations, and sensitivity analysis are necessary to evaluate whether our model is suitable for investigating adoption cascades and potential tipping-like transitions.

### Relevant Supplementary Materials

The authors provide several supplementary documents supporting the ODD protocol.

The most relevant supplements for our project are:

| Supplement | Application |
|---|---|
| S1: ODD Guidance and checklists | Reviewing and improving our ODD specification |
| S2: Summary ODD | Preparing a concise presentation of the model |
| S7: Describing simulation experiments | Preparing our experimental design and documentation |

Source: Table 1, PDF page 8.

The supplementary materials should be consulted during the final review of our model documentation and experimental design.





---

## Paper 8: Centola (2010)

### Reference

Centola, D. (2010). The spread of behavior in an online social network experiment. Science, 329(5996), 1194–1197.

DOI: https://doi.org/10.1126/science.1185231

### Research Purpose

The study investigates how the topological structure of online social networks influences the spread of behaviour.

The author examines whether clustered social networks or random social networks are more effective in facilitating individual adoption and collective behavioural diffusion.

The study particularly investigates the role of social reinforcement from multiple connected individuals.

### Theoretical Foundations

The study distinguishes between two mechanisms of diffusion.

**Simple contagion:**

A single exposure to an adopted behaviour or piece of information may be sufficient for transmission.

Random networks and long-distance connections may facilitate this type of diffusion by connecting otherwise separate social neighbourhoods.

**Complex contagion:**

Individuals may require reinforcement from multiple social contacts before adopting a behaviour.

Clustered networks can facilitate this process because connected individuals may receive reinforcing signals from several members of the same social neighbourhood.

Source: PDF page 2 (journal page 1194).

### Research Methodology

The author conducts a controlled experiment involving 1,528 participants recruited from health-related websites.

Participants are assigned to artificially structured online health communities.

Each participant creates an anonymous profile and is connected to other participants, referred to as health buddies.

The behaviour investigated is registration for an online health forum.

Participants receive notifications when their connected health buddies register for the forum.

Participants cannot communicate directly with their health buddies or modify their network connections.

This experimental design isolates the influence of network topology from several other factors affecting behavioural diffusion.

Source: PDF pages 2–3 (journal pages 1194–1195).

### Experimental Network Structures

Two network conditions are investigated.

**Clustered-lattice network:**

Participants are connected through a network containing overlapping social neighbourhoods and a high degree of local clustering.

**Random network:**

The clustered-lattice network is rewired to reduce clustering while preserving the number of neighbours assigned to each participant.

The number of neighbours remains identical between the corresponding experimental conditions.

This allows the effects of network topology to be examined independently of differences in individual network degree.

Source: Figure 1, PDF page 2 (journal page 1194).

### Behavioural Diffusion Mechanism

The experiment incorporates the following processes:

1. Participants are randomly assigned to network positions.
2. A randomly selected seed node initiates the diffusion process.
3. Connected participants receive signals encouraging them to register for the health forum.
4. When a participant adopts, their connected health buddies receive notifications.
5. Participants with multiple adopting neighbours receive multiple reinforcing signals.
6. Subsequent adoption decisions generate further social signals.
7. Collective adoption is observed over time.

The network remains fixed throughout the experiment.

Source: PDF page 3 (journal page 1195).

### Relevant Parameters and Empirical Data

| Parameter | Value or specification |
|---|---|
| Total participants | 1,528 |
| Network population size | 98, 128, and 144 |
| Connections per participant | 6 or 8 |
| Experimental conditions | Clustered-lattice and random networks |
| Independent experimental trials | 6 matched trials |
| Independent diffusion processes | 12 |
| Initial seed nodes | 1 per diffusion process |
| Observation period | 3 weeks |
| Network connections | Fixed |
| Adoption behaviour | Registration for an online health forum |

Source: PDF pages 2–4 (journal pages 1194–1196).

### Main Findings

The experimental results demonstrate that network topology can significantly influence behavioural diffusion.

| Network condition | Average final adoption | Average diffusion rate |
|---|---|---|
| Clustered-lattice network | 53.77% | 0.0002820 nodes per second |
| Random network | 38.26% | 0.0000643 nodes per second |

The average adoption percentage in clustered networks exceeds that in random networks by 15.51 percentage points.

The average diffusion rate in clustered networks is approximately 4.39 times the rate observed in random networks.

Differences in both diffusion success and diffusion speed are statistically significant (p < 0.01).

The findings support the hypothesis that clustered network structures can facilitate behavioural diffusion when adoption depends on reinforcement from multiple social contacts.

Source: Figure 2 and accompanying results, PDF pages 3–4 (journal pages 1195–1196).

### Social Reinforcement

The author examines the effect of receiving additional social signals on individual adoption.

| Social reinforcement | Statistical result |
|---|---|
| Receiving a second signal rather than one signal | Significant (p < 0.001) |
| Receiving a third signal rather than two signals | Significant (p < 0.05) |
| Additional reinforcing signals | No statistically significant increase established |

The third reinforcing signal has a smaller marginal effect than the second signal.

The author acknowledges that decreasing sample sizes may affect the statistical significance of additional signals.

The results provide empirical support for the importance of multiple social exposures in behavioural adoption.

Source: Figure 3 and accompanying results, PDF pages 3–4 (journal pages 1195–1196).

### Behavioural Commitment

The study also investigates participants' engagement with the health forum following initial adoption.

| Number of social signals received | Participants making at least one return visit |
|---|---|
| One signal | Less than 15% |
| Two signals | More than 30% |
| Three signals | 40% |

Participants who receive multiple reinforcing signals are significantly more likely to revisit the health forum than participants receiving only one signal.

The results suggest that social reinforcement may influence both initial adoption and subsequent engagement.

Source: Figure 4, PDF page 4 (journal page 1196).

### Relevance to Our ABM

The paper provides empirical support for investigating behavioural diffusion through online social networks.

Our model incorporates several related mechanisms:

- Agents represent individual online users.
- Agents interact through a fixed social network.
- Non-adopters observe the adoption behaviour of connected users.
- Adoption by multiple peers can increase individual adoption decision scores.
- Individual adoption may generate further social influence.
- Collective adoption outcomes emerge from repeated local interactions.

Our peer adoption proportion is calculated as:

S_i(t) = sum(A_j(t) for j in N_i) / |N_i|

Where:

- S_i(t) represents the observed peer adoption proportion.
- N_i represents the set of users followed by agent i.
- A_j(t) represents the adoption status of followed user j.
- |N_i| represents the number of followed users.

Our individual decision equation is:

D_i(t) = (1 - alpha) * P_i + alpha * S_i(t)

An agent adopts when:

D_i(t) >= theta

Depending on personal preferences and the model parameters, an agent may require reinforcement from multiple adopted peers before reaching the adoption threshold.

This provides a conceptual connection between complex contagion and our threshold-based adoption mechanism.

However, the exact mathematical form of our adoption equation is our own modelling assumption and is not directly derived from Centola (2010).

### Network Structure and Connectivity

The study demonstrates that network topology can influence collective diffusion independently of the number of connections per individual.

Our current model uses a directed random network in which each agent follows up to five other agents.

Although the number of followed users is fixed under the baseline configuration, the number of followers can vary between agents.

The current model does not explicitly control local network clustering.

The findings suggest that network connectivity and network topology are relevant dimensions for sensitivity analysis.

A comparison between random and clustered networks may help determine whether adoption outcomes depend on the assumed network structure.

### Implications for Our Experimental Design

Based on the findings of Centola (2010), our experiments should consider:

- Adoption trajectories over time.
- Final adoption percentages.
- Cascade magnitude beyond initial adoption.
- Adoption speed.
- Social reinforcement from multiple followed users.
- Sensitivity to network connectivity.
- Variability across independently initialized networks.

If alternative network structures are investigated, the number of followed users should be held constant wherever possible to isolate the influence of network topology.

Comparisons should also control population size, initial adoption conditions, preference distributions, and decision-rule parameters.

### Parameter Calibration

The population sizes used by Centola provide a precedent for investigating behavioural diffusion in relatively small online networks.

However, they do not establish that our baseline population of 100 agents is sufficient for identifying robust tipping-like transitions.

The experimentally observed adoption rates of 53.77% and 38.26% provide empirical context for the effects of network structure.

These percentages should not be used directly as initial sustainable purchasing adoption rates or target outcomes for our simulation.

Similarly, the observed effects of additional social signals cannot be directly converted into the social influence weight used in our model.

Our model parameters remain exploratory assumptions rather than empirically calibrated values.

### Differences and Limitations

Our model differs from Centola (2010) in several respects:

- Their study uses real participants in an online experiment.
- Our study uses computational agents.
- Their experiment investigates registration for a health forum.
- Our model represents sustainable purchasing adoption.
- Their experiment compares clustered-lattice and random networks.
- Our current model uses a directed random network.
- Their diffusion process starts from a randomly selected seed node.
- Our initial adopters are selected according to sustainability preferences.
- Their study measures behavioural commitment through return visits.
- Our model measures binary adoption without subsequent purchasing frequency.
- Their study records actual elapsed time.
- Our model uses abstract discrete simulation steps.

The author acknowledges limitations concerning the relatively low cost of registering for an online health forum and the absence of direct communication between participants.

The experimental findings cannot be directly generalized to all sustainable purchasing decisions or real social media platforms.

The paper provides evidence of online behavioural diffusion but does not establish a system-level tipping point in sustainable purchasing behaviour.

### Potential Improvements to Our Model

The study suggests the following potential improvements:

- Introduce adjustable network connectivity.
- Compare adoption trajectories across network configurations.
- Examine the influence of reinforcement from multiple adopted peers.
- Measure cascade magnitude and adoption speed.
- Evaluate the robustness of results across independently initialized networks.
- Consider a comparison between random and clustered network topologies.

Introducing dynamic social networks, direct communication, or repeated purchasing behaviour is outside the current project scope.

The primary experimental focus remains the relationship between social influence strength, initial adoption conditions, and collective adoption outcomes.





---

## 9. Literature Synthesis

### 9.1 Theoretical Foundation

The literature establishes that collective behavioural outcomes can emerge from interactions between heterogeneous individuals who respond to the behaviour of others.

Granovetter (1978) demonstrates that differences in individual behavioural thresholds can produce substantial differences in collective participation.

Watts (2002) extends this perspective to network-based interactions, showing that cascade formation depends on individual thresholds and network connectivity.

Wiedermann et al. (2020) further demonstrate that the size of an initiating minority, population composition, and individual thresholds can influence the emergence of social tipping processes.

Together, these studies provide the theoretical foundation for our threshold-based adoption mechanism.

### 9.2 Sustainable Purchasing Behaviour and Social Influence

Arce Salazar et al. (2013) provide empirical evidence that information about peers' purchasing choices can influence sustainable product selection.

Xu et al. (2026) demonstrate the relevance of consumer heterogeneity, individual attitudes, and social interactions in agent-based modelling of consumer behaviour.

These studies support representing agents with heterogeneous sustainability preferences whose adoption decisions depend partly on observed peer behaviour.

However, neither study directly establishes the mathematical form or numerical parameter values used in our model.

### 9.3 Online Social Networks and Social Reinforcement

Centola (2010) demonstrates that behavioural diffusion in online networks can depend on reinforcement from multiple social contacts.

The study also shows that network topology can influence both the magnitude and speed of behavioural diffusion.

These findings support incorporating local social interactions and peer adoption into our model.

Our directed random network provides a simplified representation of online social relationships.

Network connectivity and alternative network structures represent relevant dimensions for sensitivity analysis.

### 9.4 Adoption Cascades and Potential Tipping Points

Kaaronen and Strelkovskii (2020) demonstrate that changes in environmental conditions can generate nonlinear collective responses in sustainable behaviour.

Watts (2002), Granovetter (1978), and Wiedermann et al. (2020) provide complementary explanations of how individual thresholds, network interactions, and initial conditions can generate large-scale collective transitions.

Our model incorporates a reinforcing feedback mechanism in which adoption by connected users can increase the decision scores of non-adopters and potentially generate further adoption.

However, a rapid increase in adoption over simulation time does not independently establish a system-level tipping point.

Potential tipping-like transitions must be investigated through systematic parameter variation, repeated simulations, and sensitivity analysis.

### 9.5 Integrated Model Framework

Based on the reviewed literature, our model combines three principal components:

- Heterogeneous individual sustainability preferences.
- Local social influence through an online social network.
- Threshold-based adoption decisions.

The individual decision equation is:

D_i(t) = (1 - alpha) * P_i + alpha * S_i(t)

Where:

- D_i(t) represents the adoption decision score.
- P_i represents individual sustainability preference.
- S_i(t) represents observed peer adoption.
- alpha represents the relative weight of social influence.

A non-adopting agent adopts when:

D_i(t) >= theta

For alpha > 0, the effective peer-adoption threshold is:

phi_i = (theta - (1 - alpha) * P_i) / alpha

When 0 < alpha < 1, heterogeneous personal preferences generate heterogeneous effective peer-adoption thresholds.

The decision equation is our own simplified modelling assumption informed by the reviewed literature.

### 9.6 Literature-Based Model Design Decisions

| Model component | Supporting literature | Design decision |
|---|---|---|
| Binary adoption states | Granovetter (1978); Watts (2002) | Retain |
| Heterogeneous individual preferences | Granovetter (1978); Xu et al. (2026) | Retain |
| Local peer influence | Arce Salazar et al. (2013); Centola (2010) | Retain |
| Threshold-based adoption | Granovetter (1978); Watts (2002) | Retain |
| Reinforcing social feedback | Kaaronen and Strelkovskii (2020); Centola (2010) | Retain |
| Adjustable social influence strength | Xu et al. (2026) | Retain |
| Adjustable initial adoption conditions | Watts (2002); Wiedermann et al. (2020) | Proposed refinement |
| Adjustable network connectivity | Watts (2002); Centola (2010) | Proposed refinement |
| Synchronous updating | Wiedermann et al. (2020) | Retain |
| Irreversible adoption | Watts (2002); Wiedermann et al. (2020) | Retain as a simplifying assumption |
| Adoption stabilization | Wiedermann et al. (2020) | Proposed refinement |
| Systematic parameter sweeps | Kaaronen and Strelkovskii (2020); Xu et al. (2026) | Proposed experimental procedure |
| Repeated simulations | Watts (2002); Wiedermann et al. (2020) | Proposed experimental procedure |
| Standardized ODD documentation | Grimm et al. (2020) | Maintain and update |

### 9.7 Research Opportunity

The reviewed literature provides theoretical explanations of threshold-based collective behaviour, empirical evidence of social influence on sustainable purchasing, and experimental evidence of behavioural diffusion through online networks.

Our project combines these perspectives within a simplified agent-based model to explore how heterogeneous sustainability preferences, social influence strength, and initial adoption conditions interact to generate collective adoption outcomes.

The project does not claim that these mechanisms have never been combined in previous research.

Instead, it represents a theory-informed exploratory investigation within the scope of Applied Systems Sciences 1.

### 9.8 Implications for Experimental Design

The literature supports investigating the following primary experimental factors:

- Social influence strength.
- Initial adoption conditions.

The following parameters should also be considered for sensitivity analysis:

- Decision threshold.
- Network connectivity.
- Population size.
- Initial adopter selection strategy.
- Distribution of individual sustainability preferences.

The experimental analysis should examine:

- Initial adoption percentage.
- Final adoption percentage.
- Additional adoption beyond initial adopters.
- Adoption trajectories over time.
- Maximum adoption increase per simulation step.
- Time required to reach a stable adoption state.
- Probability of large adoption cascades.
- Variability of outcomes across repeated simulations.
- Potential abrupt changes across neighbouring parameter settings.

A zero-social-influence control scenario should be included.

Comparisons between parameter settings should use consistent random seeds wherever appropriate.

Additional adoption beyond initial adoption should not automatically be attributed to social influence because some agents may adopt based on personal preferences alone.

### 9.9 Scientific Limitations

The model is designed for theoretical exploration rather than empirical prediction.

The reviewed literature supports the general behavioural mechanisms but does not directly calibrate our numerical parameter values.

The model simplifies sustainable purchasing behaviour by excluding product prices, economic constraints, environmental affordances, dynamic preferences, and repeated purchasing decisions.

The online social network is an abstract representation rather than an empirically reconstructed social media platform.

Irreversible adoption is a simplifying assumption.

Potential tipping-like transitions should be interpreted cautiously because abrupt changes may also result from discrete thresholds, network structure, or finite population effects.

Formal bifurcation analysis and empirical validation are outside the current project scope.

### 9.10 Model Documentation and Reproducibility

Following Grimm et al. (2020), the ODD specification should describe the actual Python implementation and distinguish implemented mechanisms from proposed extensions.

Model parameters, initialization procedures, equations, submodels, and observation mechanisms should be documented consistently.

Simulation experiments should be documented separately from the model specification.

The final model and experimental procedures should be reproducible through the use of documented parameter settings, random seeds, software dependencies, and version-controlled source code.
