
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
    simulation_steps=20,
    seed=42
):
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
            min(5, len(possible_friends))
        )

    # Initialize sustainable purchasing adoption
    for user in simulation_users:
        if user.sustainable_preference >= 0.8:
            user.adopted = True

    initial_adopters = sum(
        user.adopted for user in simulation_users
    )

    adoption_history = [
        initial_adopters / num_users * 100
    ]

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
            total_adopters / num_users * 100
        )

    return {
        "initial_adoption": adoption_history[0],
        "final_adoption": adoption_history[-1],
        "adoption_history": adoption_history,
        "total_users": num_users
    }


# Test the reusable simulation

if __name__ == "__main__":
    results = run_simulation()

    print("\nReusable Simulation Results")
    print("Initial adoption:", results["initial_adoption"], "%")
    print("Final adoption:", results["final_adoption"], "%")
    print("Adoption history:", results["adoption_history"])