
# Experiment design and hypothesis testing
# Author: Md Razaul Karim

from model import run_simulation
from statistics import mean

# Research hypothesis:
# Social influence strength affects the final
# adoption rate of sustainable purchasing behaviour.

# Experiment settings
num_users = 100
decision_threshold = 0.5
simulation_steps = 20

social_influence_levels = [0.2, 0.5, 0.8]
random_seeds = range(10)

# Store experiment results
experiment_results = []

# Run experiments
for influence in social_influence_levels:

    final_adoptions = []
    adoption_histories = []

    for seed in random_seeds:

        result = run_simulation(
            num_users=num_users,
            social_influence=influence,
            decision_threshold=decision_threshold,
            simulation_steps=simulation_steps,
            seed=seed
        )

        final_adoptions.append(result["final_adoption"])

        adoption_histories.append(
            result["adoption_history"]
        )

    # Calculate final adoption statistics
    average_adoption = mean(final_adoptions)
    minimum_adoption = min(final_adoptions)
    maximum_adoption = max(final_adoptions)

    # Calculate average adoption at each time step
    average_history = []

    for step in range(simulation_steps + 1):
        step_values = [
            history[step]
            for history in adoption_histories
        ]

        average_history.append(mean(step_values))

    # Store results
    experiment_results.append({
        "social_influence": influence,
        "average_adoption": average_adoption,
        "minimum_adoption": minimum_adoption,
        "maximum_adoption": maximum_adoption,
        "average_history": average_history
    })

    # Display results
    print("\nSocial influence:", influence)

    print("Average final adoption:",
          round(average_adoption, 2), "%")

    print("Minimum final adoption:",
          round(minimum_adoption, 2), "%")

    print("Maximum final adoption:",
          round(maximum_adoption, 2), "%")

    print("Average adoption over time:",
          average_history)

print("\nTotal simulation runs:",
      len(social_influence_levels) * len(random_seeds))
