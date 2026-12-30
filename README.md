# Autonomous Drone Swarm Defense Simulation

## Overview

This project implements a discrete-time Monte Carlo simulation in Python to examine multi-agent navigation and the effectiveness of perimeter-based defensive checkpoints.

The simulation is inspired by the security and governance concerns surrounding scalable autonomous weapons, particularly those illustrated in the short film *Slaughterbots*.

Rather than modeling weapons, explosives, or lethal targeting, the project isolates benign multi-agent movement, obstacle avoidance, and defensive interception to study how different checkpoint blocking probabilities affect the number of agents reaching a designated goal.

## Research Paper

The accompanying research paper, written in IEEE format, presents the motivation, methodology, simulation results, limitations, and broader implications of the project.

**[Read the full research paper (PDF)](./Slaughterbots__Scalable_Autonomous_Weapons_and_the_Case_for_Preemptive_Governance.pdf)**

## Research Objectives

The simulation aims to:

- Model the movement of multiple independent agents through a two-dimensional corridor.
- Examine how random movement and static obstacles influence navigation.
- Evaluate the effectiveness of defensive perimeter checkpoints.
- Quantify the relationship between checkpoint blocking probability and successful goal arrival.
- Demonstrate the limitations of relying exclusively on perimeter-based defenses.

## Simulation Configuration

| Parameter | Value |
|---|---|
| Agents per trial | 30 |
| Independent trials per blocking level | 20 |
| Maximum simulation turns | 60 |
| Corridor length | 20 units |
| Corridor width | 12 units |
| Checkpoint position | x = 15 |
| Goal position | x = 20 |
| Forward movement probability | 80% |
| Blocking probabilities | 0%, 25%, 50%, 75%, 90% |

Three static obstacles are placed within the corridor to introduce navigation constraints.

## Methodology

Each simulation trial follows these steps:

1. **Initialization:** Thirty independent agents are placed at the starting boundary with randomized lateral positions.
2. **Movement:** Agents advance probabilistically along the corridor while making random lateral movements.
3. **Obstacle avoidance:** Agents encountering an obstacle register a collision and attempt a lateral sidestep.
4. **Checkpoint evaluation:** Upon reaching the defensive checkpoint, each agent faces the selected blocking probability.
5. **Outcome recording:** The simulation records whether agents reach the goal, are stopped at the checkpoint, or encounter obstacles.

The process is repeated across 20 independent trials for each of the five blocking probabilities, resulting in 100 total trials and 3,000 agent runs.

Fixed random seeds are used to make the simulation reproducible.

## Recorded Metrics

The program records three primary metrics:

- **Goal penetration:** Percentage of agents successfully reaching the designated goal.
- **Checkpoint interception:** Percentage of agents stopped at the defensive boundary.
- **Obstacle collisions:** Average number of obstacle encounters per trial.

The minimum and maximum goal-arrival percentages across trials are also reported to illustrate variation between simulation runs.

## Running the Simulation

### Requirements

- Python 3.8 or later
- No external Python packages required

The simulation uses Python's built-in `random` and `statistics` modules.

### Execution

Clone or download this repository and navigate to the project directory.

Run the following command:

```bash
python slaughterbots.py
```

The program prints the average results for each checkpoint blocking probability directly to the terminal.

## Limitations

This simulation is intentionally simplified and does not represent a realistic autonomous weapon system.

Its limitations include:

- Agents operate independently and do not communicate or coordinate.
- Movement is restricted to a two-dimensional integer grid.
- Environmental conditions such as wind, altitude, and battery limitations are not modeled.
- Obstacle avoidance uses a simplified reactive movement rule.
- Checkpoint effectiveness is represented by a fixed probability rather than a physical interception model.

Consequently, the results should be interpreted as a conceptual exploration of perimeter interception rather than a prediction of real-world defensive performance.

## Research Context

This project forms part of a broader investigation into scalable autonomous weapons, their societal implications, defensive limitations, and the need for preemptive international governance.

The research combines computational simulation, countermeasure cost comparisons, public opinion analysis, and policy recommendations informed by the Nuclear Non-Proliferation Treaty (NPT).

## Authors

**Entela Mirena**  
**Marianna Argeiti**

George R. Brown School of Engineering and Computing  
Rice University  
Houston, Texas, USA

## License

This project is intended for educational and research purposes.
