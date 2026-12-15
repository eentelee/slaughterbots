
import random
import statistics

# Simulation configuration
NUM_AGENTS = 30
NUM_TRIALS = 20
MAX_TURNS = 60

START_X = 0
CHECKPOINT_X = 15
GOAL_X = 20

OBSTACLES = {
    (6, 1),
    (10, -2),
    (13, 2)
}

BLOCK_LEVELS = [0.0, 0.25, 0.50, 0.75, 0.90]


def run_trial(block_chance, seed):
    random.seed(seed)

    reached_goal = 0
    stopped = 0
    total_bumps = 0

    for _ in range(NUM_AGENTS):
        x = START_X
        y = random.randint(-5, 5)
        was_checked = False

        for _ in range(MAX_TURNS):

            # Random forward movement
            if random.random() < 0.80:
                next_x = x + 1
            else:
                next_x = x

            # Random lateral movement
            next_y = y + random.choice([-1, 0, 1])

            # Keep agents inside corridor boundaries
            next_y = max(-6, min(6, next_y))

            # Obstacle avoidance
            if (next_x, next_y) in OBSTACLES:
                total_bumps += 1
                next_y = max(-6, min(6,
                    next_y + random.choice([-1, 1])))

            x = next_x
            y = next_y

            # Check perimeter checkpoint
            if x >= CHECKPOINT_X and not was_checked:
                was_checked = True

                if random.random() < block_chance:
                    stopped += 1
                    break

            # Check goal
            if x >= GOAL_X:
                reached_goal += 1
                break

    return reached_goal, stopped, total_bumps


def main():
    print("\nMONTE CARLO SIMULATION RESULTS")
    print("-" * 75)

    for level_index, block_chance in enumerate(BLOCK_LEVELS):

        goals = []
        stops = []
        bumps = []

        for trial in range(NUM_TRIALS):
            seed = level_index * 1000 + trial

            goal, stopped, bump = run_trial(
                block_chance, seed
            )

            goals.append(goal)
            stops.append(stopped)
            bumps.append(bump)

        mean_goal = statistics.mean(goals)
        mean_stopped = statistics.mean(stops)
        mean_bumps = statistics.mean(bumps)

        goal_percentage = mean_goal / NUM_AGENTS * 100
        stopped_percentage = mean_stopped / NUM_AGENTS * 100

        min_goal = min(goals) / NUM_AGENTS * 100
        max_goal = max(goals) / NUM_AGENTS * 100

        print(f"\nBlocking probability: {block_chance * 100:.0f}%")
        print(f"Average reaching goal: {goal_percentage:.1f}%")
        print(f"Goal range: {min_goal:.1f}% - {max_goal:.1f}%")
        print(f"Average stopped: {stopped_percentage:.1f}%")
        print(f"Average obstacle bumps: {mean_bumps:.1f}")

    print("\nSimulation complete.")


if __name__ == "__main__":
    main()
