
# Experiment design and hypothesis testing
# Author: Md Razaul Karim
# Model Version 2

# SECTION 1: Import required modules

import argparse
import csv
from pathlib import Path
from statistics import mean, median, stdev
from collections import defaultdict
from model import run_simulation


# SECTION 2: Experimental parameters

BASE = dict(
    num_users=100,
    decision_threshold=0.5,
    connections_per_user=5,
    seeding_strategy="preference",
    simulation_steps=100
)

LEVELS = [i / 20 for i in range(21)]

RATES = [0.05, 0.10, 0.20, 0.30, 0.40]

SEEDS = range(30)

METRICS = [
    "initial_adoption",
    "final_adoption",
    "cascade_magnitude",
    "max_adoption_increase",
    "stabilized",
    "stabilization_time",
    "large_cascade"
]


# SECTION 3: Function to create CSV files

def write_csv(path, rows, columns=None):

    if columns is None:
        columns = list(rows[0])

    with path.open(
        "w", newline="", encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file, fieldnames=columns
        )

        writer.writeheader()
        writer.writerows(rows)


# SECTION 4: Run experimental simulations

def run_grid(output, levels, rates, seeds, settings,
             screen_step=0.05):

    output.mkdir(parents=True, exist_ok=True)

    # Include the zero-influence control
    levels = sorted(set([0.0] + list(levels)))

    runs = []
    histories = []

    groups = defaultdict(list)
    trajectories = defaultdict(list)

    for rate in rates:

        for seed in seeds:

            control = None

            for influence in levels:

                params = dict(
                    seed=seed,
                    social_influence=influence,
                    initial_adoption_rate=rate,
                    **settings
                )

                result = run_simulation(**params)

                # Save the matched control result
                if influence == 0:
                    control = result["final_adoption"]

                # Record individual simulation results
                row = {
                    **params,
                    **{k: result[k] for k in METRICS},

                    "control_final_adoption": control,

                    "net_social_influence_effect": round(
                        result["final_adoption"] - control,
                        10
                    )
                }

                runs.append(row)

                key = (rate, influence)

                groups[key].append(row)

                # Record adoption history
                history = result["adoption_history"][:]

                # Extend history after stabilization
                if result["stabilized"]:

                    history += [history[-1]] * (
                        settings["simulation_steps"]
                        + 1 - len(history)
                    )

                assert len(history) == (
                    settings["simulation_steps"] + 1
                )

                trajectories[key].append(history)

                for step, value in enumerate(history):

                    histories.append({
                        **params,
                        "step": step,
                        "adoption_percentage": value
                    })


    # SECTION 5: Statistical summaries

    summaries = []
    average_histories = []

    for (rate, influence), rows in sorted(groups.items()):

        final = [
            r["final_adoption"] for r in rows
        ]

        times = [
            r["stabilization_time"]
            for r in rows if r["stabilized"]
        ]

        group_settings = dict(
            **settings,
            initial_adoption_rate=rate,
            social_influence=influence
        )

        summaries.append({

            **group_settings,

            "number_of_simulations": len(rows),

            "mean_final_adoption": mean(final),

            "median_final_adoption": median(final),

            "std_final_adoption": (
                stdev(final) if len(final) > 1 else None
            ),

            "min_final_adoption": min(final),

            "max_final_adoption": max(final),

            "mean_cascade_magnitude": mean(
                r["cascade_magnitude"] for r in rows
            ),

            "mean_max_adoption_increase": mean(
                r["max_adoption_increase"] for r in rows
            ),

            "stabilization_frequency": (
                len(times) / len(rows)
            ),

            "mean_stabilization_time": (
                mean(times) if times else None
            ),

            "large_cascade_probability": mean(
                r["large_cascade"] for r in rows
            ),

            "large_cascade_probability_20": mean(
                r["cascade_magnitude"] >= 20
                for r in rows
            ),

            "large_cascade_probability_40": mean(
                r["cascade_magnitude"] >= 40
                for r in rows
            ),

            "mean_net_social_influence_effect": mean(
                r["net_social_influence_effect"]
                for r in rows
            )

        })

        # Average adoption over time

        for step, values in enumerate(
            zip(*trajectories[(rate, influence)])
        ):

            average_histories.append({
                **group_settings,

                "step": step,

                "mean_adoption": mean(values),

                "std_adoption": (
                    stdev(values)
                    if len(values) > 1 else None
                )
            })


    # SECTION 6: Potential tipping-point screening

    flags = []

    for rate in rates:

        for left, right in zip(levels, levels[1:]):

            # Only screen neighbouring parameter settings
            if round(right - left, 2) != screen_step:
                continue

            a = {
                r["seed"]: r["final_adoption"]
                for r in groups[(rate, left)]
            }

            b = {
                r["seed"]: r["final_adoption"]
                for r in groups[(rate, right)]
            }

            changes = [
                b[seed] - a[seed] for seed in a
            ]

            if abs(mean(changes)) >= 10:

                flags.append({

                    "initial_adoption_rate": rate,

                    "left_influence": left,

                    "right_influence": right,

                    "mean_change_pp": mean(changes),

                    "std_change_pp": (
                        stdev(changes)
                        if len(changes) > 1 else None
                    )

                })


    # SECTION 7: Save all experimental results

    write_csv(
        output / "simulation_results.csv",
        runs
    )

    write_csv(
        output / "adoption_history.csv",
        histories
    )

    write_csv(
        output / "summary_results.csv",
        summaries
    )

    write_csv(
        output / "average_adoption_history.csv",
        average_histories
    )

    write_csv(
        output / "candidate_transitions.csv",
        flags,
        [
            "initial_adoption_rate",
            "left_influence",
            "right_influence",
            "mean_change_pp",
            "std_change_pp"
        ]
    )

    print(
        f"{len(runs)} simulations; "
        f"{len(summaries)} parameter combinations"
    )

    print(
        f"{len(flags)} candidate transitions on {screen_step:.2f} grid"
    )

    print(f"Results saved in: {output}")

    return all(r["stabilized"] for r in runs)


# SECTION 8: Select experimental mode

def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--mode",
        choices=["pilot", "full", "fine", "sensitivity"],
        default="pilot"
    )

    args = parser.parse_args()

    root = Path(__file__).resolve().parent / "results"

    # Small preliminary test

    if args.mode == "pilot":

        run_grid(
            root / "pilot",
            [0, 0.5, 1],
            [0.1, 0.2],
            range(2),
            BASE
        )

    # Complete primary experiment

    elif args.mode == "full":

        run_grid(
            root / "primary",
            LEVELS,
            RATES,
            SEEDS,
            BASE
        )

    # Fine-resolution experiments

    elif args.mode == "fine":

        fine_regions = {

            0.05: list(range(45, 56)),

            0.10: list(range(55, 61)),

            0.20: (
                list(range(70, 76))
                + list(range(80, 86))
            ),

            0.30: list(range(55, 61)),

            0.40: list(range(50, 61))

        }

        for rate, values in fine_regions.items():

            levels = [
                value / 100 for value in values
            ]

            run_grid(
                root / "fine" / f"initial_{round(rate * 100)}",
                levels,
                [rate],
                SEEDS,
                BASE,
                screen_step=0.01
            )



    # SECTION 9: Sensitivity analysis

    else:

        variants = {

            "baseline": {},

            "population_500": {
                "num_users": 500
            },

            "population_1000": {
                "num_users": 1000
            },

            "threshold_04": {
                "decision_threshold": 0.4
            },

            "threshold_06": {
                "decision_threshold": 0.6
            },

            "connections_2": {
                "connections_per_user": 2
            },

            "connections_10": {
                "connections_per_user": 10
            },

            "random_seeding": {
                "seeding_strategy": "random"
            }
        }

        for name, changes in variants.items():

            settings = {**BASE, **changes}

            levels = [0, 0.5, 1]
            rates = [0.1, 0.2, 0.4]

            stabilized = run_grid(
                root / "sensitivity" / name,
                levels,
                rates,
                SEEDS,
                settings
            )

            # Extend duration if necessary

            if not stabilized:

                run_grid(
                    root / "sensitivity" / (name + "_longer"),
                    levels,
                    rates,
                    SEEDS,
                    {
                        **settings,
                        "simulation_steps": 200
                    }
                )


# SECTION 10: Execute the program

if __name__ == "__main__":
    main()
