from dataclasses import dataclass
import random


# Stage 1: Define a social media user

@dataclass
class SocialMediaUser:
    user_id: int
    sustainable_preference: float
    adopted: bool = False


# Stage 6: Reusable simulation function

def run_simulation(
    num_users=100,
    social_influence=0.5,
    decision_threshold=0.5,
    simulation_steps=100,
    seed=42,
    initial_adoption_rate=0.20,
    connections_per_user=5,
    seeding_strategy="preference"
):
    # Validate model parameters
    if not isinstance(num_users, int) or num_users < 1:
        raise ValueError("num_users must be a positive integer")

    if not 0 <= social_influence <= 1:
        raise ValueError("social_influence must be between 0 and 1")

    if not 0 <= decision_threshold <= 1:
        raise ValueError("decision_threshold must be between 0 and 1")

    if not 0 <= initial_adoption_rate <= 1:
        raise ValueError("initial_adoption_rate must be between 0 and 1")

    if not isinstance(connections_per_user, int) or connections_per_user < 0:
        raise ValueError("connections_per_user must be a non-negative integer")

    if not isinstance(simulation_steps, int) or simulation_steps < 1:
        raise ValueError("simulation_steps must be a positive integer")

    rng = random.Random(seed)

    # Create a new population for every run
    simulation_users = [
        SocialMediaUser(
            user_id=i + 1,
            sustainable_preference=rng.random()
        )
        for i in range(num_users)
    ]

    # Create a new social network
    simulation_connections = {}

    for user in simulation_users:
        possible_friends = [
            other.user_id
            for other in simulation_users
            if other.user_id != user.user_id
        ]

        simulation_connections[user.user_id] = rng.sample(
            possible_friends,
            min(connections_per_user, len(possible_friends))
        )

    # Initialize sustainable purchasing adoption
    num_initial_adopters = round(
        num_users * initial_adoption_rate
    )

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

    initial_adopters = sum(
        user.adopted for user in simulation_users
    )

    adoption_history = [
        round(initial_adopters / num_users * 100, 10)
    ]

    # Initialize stabilization indicators
    stabilized = False
    stabilization_time = None

    # Simulate social influence over time
    for step in range(simulation_steps):
        new_adopters = []

        for user in simulation_users:
            if user.adopted:
                continue

            followed_users = simulation_connections[user.user_id]

            adopted_friends = sum(
                simulation_users[friend_id - 1].adopted
                for friend_id in followed_users
            )

            peer_adoption = (
                adopted_friends / len(followed_users)
                if followed_users else 0
            )

            decision_score = (
                (1 - social_influence) * user.sustainable_preference
                + social_influence * peer_adoption
            )

            if decision_score >= decision_threshold:
                new_adopters.append(user)

        # Update all users simultaneously
        for user in new_adopters:
            user.adopted = True

        total_adopters = sum(
            user.adopted for user in simulation_users
        )

        adoption_history.append(
            round(total_adopters / num_users * 100, 10)
        )

        # Stop when no additional agents adopt
        if not new_adopters:
            stabilized = True
            stabilization_time = step + 1
            break

    # Calculate cascade magnitude
    cascade_magnitude = round(
        adoption_history[-1] - adoption_history[0],
        10
    )

    # Classify large adoption cascades
    large_cascade = cascade_magnitude >= 30.0

    # Calculate maximum single-step adoption increase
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

    return {
        "initial_adoption": adoption_history[0],
        "final_adoption": adoption_history[-1],
        "adoption_history": adoption_history,
        "total_users": num_users,
        "stabilized": stabilized,
        "stabilization_time": stabilization_time,
        "cascade_magnitude": cascade_magnitude,
        "max_adoption_increase": max_adoption_increase,
        "large_cascade": large_cascade
    }


# Test the reusable simulation

if __name__ == "__main__":
    results = run_simulation()

    print("\nReusable Simulation Results")
    print("Initial adoption:", results["initial_adoption"], "%")
    print("Final adoption:", results["final_adoption"], "%")
    print("Adoption history:", results["adoption_history"])