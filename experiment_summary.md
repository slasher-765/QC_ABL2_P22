# Noisy Grover: generated experiment summary

Profile: full
Qubits: [3, 4, 5, 6, 7, 8, 9, 10]
Scenarios: 128; exact sweep rows: 2592

Only oracle CX gates are noisy. All costs are expected oracle calls including one ideal verification per run.

- ideal: 8/8 scenarios beat replacement; 8/8 beat no replacement.
  Peak success range: 0.94531 to 0.99995. Peak iteration range: 2 to 25.
  Peak and minimum-cost k differ in 8 scenarios.
- depolarizing: 37/64 scenarios beat replacement; 30/64 beat no replacement.
  Peak success range: 0.00098 to 0.93071. Peak iteration range: 1 to 8.
  Peak and minimum-cost k differ in 54 scenarios.
- coherent: 41/56 scenarios beat replacement; 36/56 beat no replacement.
  Peak success range: 0.00263 to 0.99772. Peak iteration range: 0 to 36.
  Peak and minimum-cost k differ in 52 scenarios.

## Optimizer comparison (averages across scenarios and seeds)
- budget_grid: mean search shots 1952.0; mean total shots 6048.0; mean exact regret 0.030533.
- full_grid: mean search shots 5184.0; mean total shots 9280.0; mean exact regret 0.002733.
- optuna_tpe: mean search shots 1952.0; mean total shots 6048.0; mean exact regret 0.060713.

## Fit diagnostics
- coherent: median RMSE 0.006531; successful fits 56/56.
- depolarizing: median RMSE 0.000496; successful fits 64/64.

## Limitations
- One target per n in main sweep; target/decomposition dependence is not fully explored.
- No hardware connectivity, idle, readout, verification or diffuser error; two specified oracle noise channels only.
- Grid thresholds are brackets, not continuous or universal thresholds. Coherent noise need not be monotone.
- Simulated shot counts and optimizer measurements are binomial draws from Aer probabilities; offline computation excluded from shot counts.
- TPE results are descriptive across tested scenarios, not proof of superiority. Fit functions are approximate for local noise.
- CPU/GPU simulator timings are not real quantum-device timings; no wall-clock quantum advantage is established.
- Cached scenarios may come from a different classical device; source_device and scenario_seconds are recorded. GPU acceleration does not change the oracle-query model.
