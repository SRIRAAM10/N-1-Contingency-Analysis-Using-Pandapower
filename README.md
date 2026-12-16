# N-1 Contingency Analysis Using Pandapower

## Project Overview

This project implements **N-1 Contingency Analysis** on a custom 5-bus transmission network using Python and Pandapower.

The objective is to evaluate power-system security under transmission-line outage conditions by performing load-flow simulations and identifying voltage violations, transmission-line overloads, and critical contingencies.

The project automates the simulation of individual transmission-line outages and generates contingency reports and network visualizations.

## Network Configuration

The power system consists of:

- 5 buses operating at 110 kV.
- 7 transmission lines.
- 1 External Grid (Slack Bus).
- 1 PV Generator.
- 4 Loads.

### Network Topology

| Bus | Name | Voltage Level |
|---|---|---|
| Bus 0 | North | 110 kV |
| Bus 1 | South | 110 kV |
| Bus 2 | Lake | 110 kV |
| Bus 3 | Main | 110 kV |
| Bus 4 | Elm | 110 kV |

## Objectives

- Develop a custom five-bus power-system model.
- Perform base-case load-flow analysis.
- Implement automated N-1 transmission-line contingency analysis.
- Evaluate bus voltage limits and transmission-line loading.
- Identify critical transmission-line outages.
- Determine worst-case voltage and line-loading conditions.
- Generate automated CSV reports.
- Visualize critical contingencies using Matplotlib.

## Methodology

1. Create the five-bus transmission network using Pandapower.
2. Define transmission-line parameters, generator specifications, and load demands.
3. Execute the base-case load-flow analysis.
4. Disconnect one transmission line at a time.
5. Run load flow for each contingency.
6. Calculate maximum and minimum bus voltages.
7. Determine maximum transmission-line loading.
8. Compare results against predefined operating limits.
9. Identify critical contingencies and record worst-case conditions.
10. Generate CSV reports and network visualizations.

## Operating Limits

| Parameter | Limit |
|---|---|
| Maximum Bus Voltage | 1.05 pu |
| Minimum Bus Voltage | 0.95 pu |
| Maximum Line Loading | 100% |

## Technologies Used

- Python
- Pandapower
- NumPy
- Pandas
- Matplotlib

## Project Outputs

### 1. Contingency Report

`Contingency_Report.csv`

Contains the results of every simulated transmission-line outage, including:

- Outaged transmission line.
- Maximum bus voltage.
- Maximum voltage bus.
- Minimum bus voltage.
- Minimum voltage bus.
- Maximum line loading.
- Most-loaded transmission line.
- Load-flow convergence status.

### 2. Worst-Case Report

`Worst_Case_Report.csv`

Stores the extreme operating conditions across the converged N-1 contingencies:

- Maximum voltage and corresponding bus.
- Minimum voltage and corresponding bus.
- Maximum line loading and corresponding line.
- Associated outaged transmission line for each condition.

### 3. Network Visualization

`Contingency_Analysis.png`

Provides a graphical representation of the five-bus network and highlights critical outaged lines.

## Key Power-System Concepts

- Load Flow Analysis
- N-1 Contingency Analysis
- Voltage Security Assessment
- Thermal Security Assessment
- Transmission-Line Loading
- Critical Contingency Identification
- Power-System Planning

## Future Enhancements

- Implement contingency ranking using a severity index.
- Incorporate PTDF and LODF-based contingency screening.
- Perform generator redispatch after critical contingencies.
- Investigate reactive power compensation for voltage improvement.
- Evaluate network reinforcement strategies.
- Extend the model to renewable energy integration.
- Implement Optimal Power Flow (OPF).

## Disclaimer

This project uses a custom five-bus transmission network with assumed line parameters and ratings. It is intended for educational and power-system engineering practice and is not a representation of an officially validated IEEE benchmark network.

## Author

**Sriraam**

Electrical and Electronics Engineering

## License

This project is available under the MIT License.
