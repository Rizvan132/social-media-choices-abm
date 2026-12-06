
from dataclasses import dataclass
import random


# Stage 1: Define a social media user

@dataclass
class SocialMediaUser:
    user_id: int
    sustainable_preference: float
    adopted: bool = False


# Create two example users

user1 = SocialMediaUser(1, 0.8)
user2 = SocialMediaUser(2, 0.3)

print("Example users:")
print(user1)
print(user2)


# Stage 2: Create 100 social media users

random.seed(42)

users = []

for i in range(100):
    user = SocialMediaUser(
        user_id=i + 1,
        sustainable_preference=random.random()
    )

    users.append(user)

print("\nTotal social media users:", len(users))

print("\nFirst five users:")

for user in users[:5]:
    print(user)


# Stage 3: Create social network connections

connections = {}

for user in users:
    possible_friends = [
        other.user_id
        for other in users
        if other.user_id != user.user_id
    ]

    connections[user.user_id] = random.sample(
        possible_friends, 5
    )


print("\nSocial Network Connections")

for user_id in range(1, 6):
    print(
        f"User {user_id} follows users:",
        connections[user_id]
    )

# Stage 4: Initial sustainable purchasing adoption

initial_adoption_threshold = 0.8

for user in users:
    if user.sustainable_preference >= initial_adoption_threshold:
        user.adopted = True

initial_adopters = sum(user.adopted for user in users)

print("\nInitial Sustainable Purchasing Adoption")
print("Total users:", len(users))
print("Initial adopters:", initial_adopters)
print(f"Initial adoption rate: {initial_adopters / len(users) * 100:.1f}%")


# Stage 5: Social influence and adoption over time

social_influence = 0.5
decision_threshold = 0.5
simulation_steps = 20

adoption_history = []

for step in range(simulation_steps):

    # Record decisions before updating agents
    new_adopters = []

    for user in users:

        if user.adopted:
            continue

        # Find people this user follows
        followed_users = connections[user.user_id]

        # Count how many followed users have adopted
        adopted_friends = sum(
            users[friend_id - 1].adopted
            for friend_id in followed_users
        )

        # Calculate proportion of adopted friends
        peer_adoption = adopted_friends / len(followed_users)

        # Combine personal preference and social influence
        decision_score = (
            (1 - social_influence) * user.sustainable_preference
            + social_influence * peer_adoption
        )

        if decision_score >= decision_threshold:
            new_adopters.append(user)

    # Update everyone after decisions are calculated
    for user in new_adopters:
        user.adopted = True

    total_adopters = sum(user.adopted for user in users)
    adoption_rate = total_adopters / len(users) * 100

    adoption_history.append(adoption_rate)

    print(
        f"Step {step + 1}: "
        f"Adopters = {total_adopters}, "
        f"Adoption rate = {adoption_rate:.1f}%"
    )

print("\nFinal adoption rate:", adoption_history[-1], "%")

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