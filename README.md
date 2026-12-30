
# Autonomous Drone Swarm Defense Simulation

A Python-based Monte Carlo simulation exploring multi-agent navigation, obstacle avoidance, and the effectiveness of defensive checkpoints. The project is inspired by the security and governance concerns surrounding scalable autonomous weapons, including those raised in the short film *Slaughterbots*.

The simulation does not model weapons, explosives, or lethal targeting. Instead, it isolates benign movement and defensive interception to examine the limitations of perimeter-based defense systems.

## Project Objectives

- Simulate multiple agents navigating a two-dimensional corridor.
- Model probabilistic movement and obstacle avoidance.
- Introduce defensive checkpoints and evaluate their effectiveness.
- Compare the probability of interception against successful goal arrival.
- Examine the limitations of perimeter-based defenses under varying conditions.

## Simulation Configuration

| Parameter | Value |
|---|---:|
| Agents per trial | 30 |
| Independent trials per blocking level | 20 |
| Maximum turns per trial | 60 |
| Corridor dimensions | 20 × 12 |
| Checkpoint position | x = 15 |
| Goal position | x = 20 |
| Forward movement probability | 80% |
| Blocking probabilities | 0%, 25%, 50%, 75%, 90% |
| Static obstacles | 3 |

## Methodology

The simulation uses a discrete-time, randomized movement model:

1. Agents are initialized at randomized lateral positions.
2. Each agent moves forward with a specified probability and may also move laterally.
3. Agents encounter static obstacles and attempt to navigate around them.
4. Agents reaching the defensive checkpoint are subject to interception based on the assigned blocking probability.
5. Each trial records the resulting outcomes, including successful goal arrival and checkpoint interception.

The simulation runs 20 independent trials for each of five blocking probabilities, producing 100 trials and up to 3,000 individual agent runs. Fixed random seeds are used to support reproducibility.

## Metrics

The simulation records and compares:

- **Goal penetration:** Proportion of agents that successfully reach the goal.
- **Checkpoint interception:** Proportion of agents intercepted at the defensive checkpoint.
- **Obstacle collisions:** Number of collisions with static obstacles.
- **Goal-arrival rates:** Minimum and maximum observed rates across trials.

## Running the Simulation

### Requirements

- Python 3.8 or later
- No external dependencies

### Instructions

Clone the repository:

```bash
git clone https://github.com/eentelee/slaughterbots.git
cd slaughterbots
```

Run the simulation:

```bash
python slaughterbots.py
```

The simulation uses Python's built-in `random` and `statistics` modules.

## Limitations

The model is intentionally simplified and has several limitations:

- Agents do not coordinate or communicate with one another.
- Movement is restricted to a two-dimensional integer grid.
- Environmental factors such as wind, altitude, and battery constraints are not modeled.
- Obstacle avoidance is reactive and simplified.
- Checkpoint effectiveness is represented by a fixed probability rather than a more complex detection and interception system.

These assumptions make the simulation useful for exploring basic defensive principles, but its results should not be interpreted as predictions of real-world system performance.

## Research Context

This project examines the broader implications of scalable autonomous weapons and the challenges of defending against systems involving multiple autonomous agents.

The accompanying research paper discusses the simulation methodology and results alongside countermeasure cost comparisons, public opinion analysis, and policy recommendations informed by the Nuclear Non-Proliferation Treaty (NPT). It considers both the technical limitations of perimeter-based defenses and the broader case for preemptive governance.

## Research Paper

The accompanying paper was written in IEEE format as part of the project. It presents the motivation, methodology, simulation results, limitations, and broader implications of the work.

**[Read the research paper (PDF)](./Slaughterbots__Scalable_Autonomous_Weapons_and_the_Case_for_Preemptive_Governance.pdf)**

## Authors

**Entela Mirena** and **Marianna Argeiti**

George R. Brown School of Engineering and Computing  
Rice University
