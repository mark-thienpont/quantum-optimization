# Part 5 — Benchmarking Methodology

**Quantum & Classical Combinatorial Optimization — Integrated Report Series**

**Author:** Mark Thienpont
**Date:** March 2026
**Scope:** How to measure and compare solver performance rigorously and fairly — covering metrics, benchmark design, statistical handling, pitfalls, quantum-inspired absence from mainstream benchmarks, suitability metrics, and the three critical missing experiments.

---

## Table of Contents

1. Executive Summary
2. Terminology List
3. Main Text
   - 5.1 — Metrics for Solver Comparison
   - 5.2 — Benchmark Instance Design for Fair Cross-Paradigm Comparison
   - 5.3 — Statistical Handling of Stochastic Solvers
   - 5.4 — Key Pitfalls That Invalidate Quantum-Classical Comparisons
   - 5.5 — Why Quantum-Inspired Solvers Are Absent from Mainstream Benchmarks
   - 5.6 — Metrics for Solver-Paradigm Suitability Assessment
   - 5.7 — Three Critical Missing Experiments
4. Reference List

---

## Executive Summary

Rigorous benchmarking is the foundation upon which solver comparisons must rest, yet the quantum optimisation field suffers from persistent methodological weaknesses that inflate quantum claims and obscure the true competitive landscape. This report addresses seven questions spanning metric definitions, benchmark design, statistical methodology, and critical gaps.

The metric landscape is richer than most quantum benchmarking papers acknowledge [1, 2, 3]. Time-to-solution (TTS) at 99% success probability is the standard for annealing and quantum-inspired solvers, but what constitutes "wall-clock time" is contentious — D-Wave has formalised three overhead milestones (anneal-only, QPU access, full embedding) that can span three orders of magnitude [1, 3]. Time-to-epsilon (TTε), introduced by Munoz-Bauza and Lidar (2025), generalises TTS for approximate optimisation and enabled the first demonstration of quantum scaling advantage [4]. For gate-based QAOA, the approximation ratio relative to the classical Goemans-Williamson guarantee of 0.878 for MaxCut is the standard quality metric [1, 5, 6]. Speedup classification must distinguish per-instance speedup (which may reflect cherry-picking), constant speedup (useful but not scaling), and scaling advantage where speedup grows with problem size N — the only form that qualifies as genuine quantum advantage [1, 7].

Benchmark design must satisfy three conditions for fair cross-paradigm comparison: classically hard instances (to avoid trivially easy problems that inflate quantum claims), matched problem representations (same instance presented in each paradigm's native format), and realistic overhead accounting (including formulation time, embedding, compilation, and post-processing) [1, 7, 8]. Standard benchmark libraries exist (G-set for MaxCut, QPLIB for quadratic programming, MQLib for large-scale QUBO, TSPLIB and CVRPLIB for routing, MiniZinc instances for CP) but no unified cross-paradigm benchmark set exists [1, 8].

Three critical missing experiments would most advance the field: (1) a controlled cross-paradigm benchmark where the same industrial problem is formulated for Gurobi, Fujitsu DA, Toshiba SQBM+, D-Wave hybrid, and QAOA with matched time budgets and full overhead accounting; (2) a systematic study of the QUBO encoding penalty — measuring how much solution quality degrades when a constrained problem is reformulated as QUBO versus solved in its native formulation; and (3) a large-scale quantum-inspired vs QAOA head-to-head on the same instances, which has never been published despite being the most practically relevant comparison [1].

---

## Terminology List

| Term | Definition |
|------|-----------|
| **Approximation ratio** | Solution quality metric: the ratio of the found solution's objective value to the true optimum (≤ 1 for maximisation). For QAOA on MaxCut, compared against the GW guarantee of 0.878 [1, 5, 6]. |
| **Dolan-Moré performance profile** | A graphical method for comparing multiple solvers across a benchmark set, plotting the fraction of problems solved within a factor τ of the best solver's time [9]. |
| **Effective optimal depth** | The QAOA circuit depth beyond which noise degrades performance faster than additional layers improve it — a hardware-specific ceiling determining practical QAOA performance [1, 10]. |
| **G-set** | A standard collection of MaxCut benchmark instances with up to 20,000 vertices, widely used for evaluating combinatorial solvers [1, 11]. |
| **Mittelmann benchmarks** | Hans Mittelmann's continuously updated benchmarks at Arizona State University comparing commercial and open-source LP/MILP/NLP solvers on standardised test sets [12]. |
| **MQLib** | A library of large-scale MaxCut and QUBO benchmark instances used for evaluating heuristic solvers at scale [1]. |
| **Optimality gap** | The difference between the best known solution and the current solution, expressed as a percentage of the best known value [1]. |
| **Overhead milestones** | D-Wave's three-level accounting for what constitutes time-to-solution: Milestone 0 (anneal time only), Milestone 1 (QPU access overhead), Milestone 2 (full embedding time) [1, 3]. |
| **Performance profile** | See Dolan-Moré performance profile [9]. |
| **QPLIB** | The Quadratic Programming Library; a benchmark set for quadratic optimisation problems [13]. |
| **Shot count** | The number of quantum circuit executions needed to estimate expectation values in QAOA/VQE — a major resource contributor often omitted from TTS comparisons [1]. |
| **Success probability** | The fraction of solver runs that find the ground state (optimal solution); denoted p in TTS calculations [1, 3]. |
| **TTS (Time-to-Solution)** | Total wall-clock time for a probabilistic solver to find the optimal solution with target probability P (typically 99%): TTS(P) = t_run × ⌈ln(1−P) / ln(1−p)⌉ [1, 3]. |
| **TTε (Time-to-Epsilon)** | Time to find a solution within ε of the ground state energy; avoids requiring exact ground state knowledge [4]. |
| **TTT (Time-to-Target)** | Time to match a reference energy level; avoids requiring ground state knowledge [3]. |

---

## Main Text

### 5.1 — Metrics for Solver Comparison

The combinatorial optimisation benchmarking literature uses several precisely defined metrics, and confusion between them is a frequent source of misleading claims [1, 2, 3].

**Time-to-solution (TTS).** TTS is the dominant metric for annealing and quantum-inspired solvers. It measures the total time for a probabilistic solver to find the ground state at least once with a target probability P. The formula is TTS(P) = t_run × ⌈ln(1 − P) / ln(1 − p)⌉, where t_run is the time per single run and p is the per-run success probability [1, 3]. TTS₉₉ (P = 0.99) is the standard convention. What constitutes t_run for quantum hardware is contentious: D-Wave's anneal time is 1–2,000 μs, but programming and readout add milliseconds. D-Wave has formalised three overhead milestones [3]: Milestone 0 counts only anneal time, Milestone 1 includes QPU access overhead, Milestone 2 adds embedding time. The difference between milestones spans orders of magnitude and has been a persistent source of controversy in speedup claims [1, 3, 7].

**Time-to-target (TTT) and time-to-epsilon (TTε).** TTT, introduced by King and McGeoch (2015), avoids requiring knowledge of the ground state [3]. TTε, introduced by Munoz-Bauza and Lidar (2025), generalises TTS for approximate optimisation — measuring the time to find a solution within ε of the optimal energy [4]. This metric enabled the first demonstration of quantum scaling advantage because it allows comparison on problems where the exact ground state is unknown [4].

**Solution quality metrics.** Approximation ratio (solution found / optimal, ≤ 1 for maximisation) and optimality gap quantify solution quality [1]. For QAOA on MaxCut, the approximation ratio is compared against the Goemans-Williamson classical guarantee of 0.878 [5, 6]. QAOA at depth p=1 guarantees only 0.6924 on 3-regular graphs — well below GW [1, 5].

**Speedup classification.** The taxonomy formalised by Rønnow et al. (2014) remains the standard [7]: per-instance speedup (one specific problem instance — may reflect cherry-picking), constant speedup (a fixed factor independent of size — useful but limited), and scaling advantage (speedup grows with problem size N — the only form constituting genuine quantum advantage) [1, 7]. Claiming "quantum speedup" without specifying which type is scientifically meaningless.

**Gate-based specific metrics.** For QAOA and VQE, circuit depth p directly affects both solution quality and noise accumulation [1, 10]. The effective optimal depth is the depth beyond which noise degrades faster than depth improves — a hardware-specific ceiling [1, 10]. Shot count (number of circuit executions for expectation value estimation) is a major resource contributor often omitted from TTS comparisons, creating an unfair advantage for gate-based claims [1].

### 5.2 — Benchmark Instance Design for Fair Cross-Paradigm Comparison

Fair cross-paradigm benchmarking requires three conditions that are rarely met simultaneously [1, 7, 8].

**Condition 1: Classically hard instances.** Benchmarks must use instances that are genuinely difficult for classical methods. Katzgraber et al. (2014) demonstrated that random Chimera spin glasses — the benchmark used in early D-Wave evaluations — lacked a finite-temperature phase transition, making them inherently easy for classical heuristics and artificially flattering quantum performance [8]. The lesson: instance hardness must be verified against state-of-the-art classical solvers before quantum claims are made [1, 8].

**Condition 2: Matched problem representations.** The same problem instance must be presented in each paradigm's native format: MILP for Gurobi, QUBO for Ising machines, circuit parameters for QAOA. Comparing a QUBO formulation against a MILP formulation of the same problem is not a solver comparison — it is a formulation comparison, confounding solver performance with encoding quality [1, 2].

**Condition 3: Realistic overhead accounting.** All costs must be included: problem formulation time, embedding (for quantum annealers), circuit compilation (for gate-based), classical pre/post-processing, hyperparameter tuning, and repeated runs for statistical reliability [1, 3, 7]. The Anduril/Davidson defence planning study claiming ≥10× time-to-solution improvement with D-Wave was criticised because the classical baseline was not identified as state-of-the-art [14].

**Standard libraries.** G-set (MaxCut, up to 20,000 vertices) [11], QPLIB (quadratic programming) [13], MQLib (large-scale QUBO), TSPLIB and CVRPLIB (routing), and MiniZinc instances (constraint programming) provide standardised test sets within individual paradigms. The Mittelmann benchmarks provide the most authoritative ongoing comparison of LP/MILP/NLP solvers [12]. No unified cross-paradigm benchmark exists — this is identified as Barrier 3 in the auto-orchestration analysis (Part 4, Section 4E.1).

### 5.3 — Statistical Handling of Stochastic Solvers

Stochastic solvers (SA, quantum annealing, quantum-inspired, QAOA) require careful statistical treatment that many benchmarking papers omit [1, 9].

**Repeated runs.** Stochastic solvers must be run multiple times to estimate success probability p and compute TTS. The number of repetitions affects the reliability of the estimate. Best practice: at least 100 runs per instance for TTS estimation, with bootstrap confidence intervals [1, 9].

**Confidence intervals.** TTS estimates have uncertainty propagated from the estimated success probability p. When p is small (rare-event regime), TTS can be dramatically sensitive to small changes in the estimate of p. Reporting TTS without confidence intervals is incomplete [1, 3].

**Dolan-Moré performance profiles.** For comparing multiple solvers across a benchmark set, performance profiles (Dolan and Moré, 2002) plot the fraction of problems solved within a factor τ of the best solver's time [9]. This avoids the distortion of geometric means (which can be dominated by outliers) and provides a complete picture of solver robustness across the benchmark set [9].

**Median vs mean vs best.** Reporting the best run across many attempts (as some quantum papers do) is statistically misleading unless the number of attempts is accounted for in the time budget. The median of multiple runs is more robust than the mean for heavy-tailed distributions, which are typical for stochastic combinatorial solvers [1].

### 5.4 — Key Pitfalls That Invalidate Quantum-Classical Comparisons

Six recurring pitfalls undermine quantum-classical benchmarking studies [1, 7, 8, 15].

**Pitfall 1: Weak classical baselines.** Comparing quantum solvers against single-core, untuned SA rather than state-of-the-art parallel-tempered or GPU-accelerated classical methods. Chandarana et al. (2026) demonstrated this explicitly: IBM Heron matched single-core SA but lost to GPU-accelerated classical solvers [15].

**Pitfall 2: Incomplete time accounting.** Omitting embedding time (quantum annealing), compilation time (gate-based), or post-processing time. D-Wave's overhead milestones illustrate the magnitude of the issue [1, 3].

**Pitfall 3: Cherry-picked instances.** Selecting problem instances that favour quantum hardware (e.g., hardware-native topologies) without testing on representative or adversarial instances [1, 7]. Denchev et al.'s (2016) 10⁸× speedup was on instances specifically designed to favour quantum tunnelling [16].

**Pitfall 4: Mismatched formulations.** Comparing QUBO-encoded problems on quantum hardware against native MIP formulations on classical hardware, attributing the difference to solver performance rather than formulation overhead [1, 2].

**Pitfall 5: Ignoring the embedded variable count.** Reporting logical qubit counts rather than physical qubit requirements after embedding. A 177-variable fully connected QUBO requires all 5,627 qubits on D-Wave Advantage [1, 17].

**Pitfall 6: Hyperparameter favouritism.** Extensively tuning quantum solver parameters (anneal schedule, chain strength, number of reads) while using default classical solver settings [1, 7].

### 5.5 — Why Quantum-Inspired Solvers Are Absent from Mainstream Benchmarks

Quantum-inspired solvers (Fujitsu DA, Toshiba SQBM+, NEC VA) are conspicuously absent from mainstream optimisation benchmarks (Mittelmann, MIPLIB, MiniZinc Challenge), despite strong performance in academic studies [1, 12, 18].

**Structural barrier 1: Input format mismatch.** Mainstream benchmarks accept MPS (LP/MILP), FlatZinc (CP), or CNF (SAT) formats. Quantum-inspired solvers accept QUBO/Ising format. No automated, lossless translation exists between constrained MPS/FlatZinc models and unconstrained QUBO [1, 12].

**Structural barrier 2: No optimality certification.** Mainstream benchmarks evaluate both solution quality and provable optimality. Quantum-inspired solvers are heuristic — they provide solutions but not optimality certificates [1, 12]. The Mittelmann benchmarks, for example, compare time to proven optimality, a metric that heuristic solvers cannot compete on.

**Structural barrier 3: Vendor ecosystem isolation.** Each quantum-inspired vendor provides its own SDK, cloud platform, and instance format, creating a fragmented ecosystem without a common evaluation framework [1, 18]. Fixstars Amplify partially addresses this by providing a unified API across multiple backends, but it is itself a commercial product rather than an independent benchmarking infrastructure [18].

**Structural barrier 4: Community isolation.** The quantum optimisation community and the mathematical programming community have limited overlap. Papers benchmarking Fujitsu DA are published in quantum computing venues (Frontiers in Physics, Scientific Reports), not in operations research journals (Mathematical Programming, Operations Research) where mainstream solver comparisons appear [1, 12].

### 5.6 — Metrics for Solver-Paradigm Suitability Assessment

Given the variety of solver paradigms available, practitioners need a framework for determining which paradigm suits a given problem [1, 2].

**Five suitability dimensions.** The following framework synthesises practitioner consensus and the benchmarking evidence reviewed in Part 4:

*Dimension 1: Constraint structure.* Linear equalities/inequalities → MILP. Logical/combinatorial (allDifferent, cumulative) → CP-SAT. Binary quadratic with dense coupling → QUBO/Ising. Higher-order polynomial → PUBO. Mixed → hybrid decomposition [1, 2].

*Dimension 2: Variable types.* Binary → QUBO or MILP. Integer → MILP. Continuous → LP/NLP. Permutation/sequencing → Stride/Hexaly list variables. Set membership → Stride/Hexaly set variables [1, 2].

*Dimension 3: Problem scale.* Up to ~3,000 sparse variables → exact solver (Gurobi). Up to ~200 dense variables → exact solver or native QPU. 200–10,000 variables → quantum-inspired or classical heuristics. 10,000–10M variables → quantum-inspired hardware or decomposition [1, 2].

*Dimension 4: Solution quality requirement.* Proven optimality → MILP only. Near-optimal (< 1% gap) → MILP or quantum-inspired. Good feasible solution (< 5% gap) → any heuristic. Any feasible solution → SA or quantum-inspired [1, 2].

*Dimension 5: Time budget.* Milliseconds → precomputed lookup or simple heuristic. Seconds → MILP (if tractable) or quantum-inspired. Minutes → MILP with decomposition or LNS. Hours → any approach with full tuning [1, 2].

### 5.7 — Three Critical Missing Experiments

Three experiments, if conducted rigorously, would most advance the field's understanding of quantum-classical performance boundaries [1].

**Missing experiment 1: Controlled cross-paradigm industrial benchmark.** Take 50 representative industrial optimisation problems (routing, scheduling, portfolio, network design) and formulate each in: (a) native MIP for Gurobi, (b) native CP for CP-SAT, (c) QUBO for Fujitsu DA and Toshiba SQBM+, (d) QUBO for D-Wave hybrid, and (e) QAOA circuit. Apply matched time budgets (1 second, 10 seconds, 60 seconds, 600 seconds) with full overhead accounting. Report solution quality, time-to-target, and formulation overhead for each paradigm. No such study exists [1].

**Missing experiment 2: Systematic QUBO encoding penalty measurement.** For 100 constrained optimisation problems with known optima, measure the solution quality achieved by: (a) Gurobi on native MILP, (b) Gurobi on QUBO reformulation (MIQP), (c) Fujitsu DA on QUBO, (d) D-Wave hybrid on QUBO. This would quantify, for the first time, how much performance degradation is attributable to QUBO encoding versus solver limitations [1, 2].

**Missing experiment 3: Quantum-inspired vs QAOA head-to-head.** Run Fujitsu DA, Toshiba SQBM+, and the best available QAOA implementation (Quantinuum H2-1) on the same MaxCut and portfolio instances at matched scales (50, 100, 200, 500 variables). No published study was identified that directly benchmarks QAOA on real hardware against quantum-inspired solvers on the same problem instances [1]. Given that indirect evidence suggests a 100–100,000× gap in addressable problem size, this comparison would quantify the practical relevance of gate-based optimisation in the current era.

---

## Reference List

[1] Mohseni, M. et al. "Ising machines as hardware solvers of combinatorial optimization problems." Nature Reviews Physics, 4, 363–381, 2022. https://www.nature.com/articles/s42254-022-00440-8

[2] Quinton, F. A. et al. "Quantum annealing applications, challenges and limitations for optimisation problems compared to classical solvers." Scientific Reports, 15, 96220, 2025. https://www.nature.com/articles/s41598-025-96220-2

[3] McGeoch, C. C. & Bernstein, E. "Milestones on the Quantum Utility Highway: Quantum Annealing Case Study." ACM Trans. Quantum Computing, 5(2), 1–32, 2023. https://dl.acm.org/doi/10.1145/3674150

[4] Munoz-Bauza, H. & Lidar, D. A. "Scaling advantage in approximate optimization with quantum annealing." Physical Review Letters, 134(16), 160601, 2025. https://arxiv.org/abs/2401.07184

[5] Goemans, M. X. & Williamson, D. P. "Improved approximation algorithms for maximum cut and satisfiability problems using semidefinite programming." Journal of the ACM, 42(6), 1115–1145, 1995. https://dl.acm.org/doi/10.1145/227683.227684

[6] Farhi, E., Goldstone, J. & Gutmann, S. "A Quantum Approximate Optimization Algorithm." arXiv:1411.4028, 2014. https://arxiv.org/abs/1411.4028

[7] Rønnow, T. F. et al. "Defining and detecting quantum speedup." Science, 345(6195), 420–424, 2014. https://www.science.org/doi/10.1126/science.1252319

[8] Katzgraber, H. G., Hamze, F. & Andrist, R. S. "Glassy Chimeras could be blind to quantum speedup." Physical Review X, 4(2), 021008, 2014. https://journals.aps.org/prx/abstract/10.1103/PhysRevX.4.021008

[9] Dolan, E. D. & Moré, J. J. "Benchmarking optimization software with performance profiles." Mathematical Programming, 91(2), 201–213, 2002. https://link.springer.com/article/10.1007/s101070100263

[10] Franca, D. S. & García-Patrón, R. "Limitations of optimization algorithms on noisy quantum devices." Nature Physics, 17, 1221–1227, 2021. https://www.nature.com/articles/s41567-021-01356-3

[11] Ye, Y. "G-set: A benchmark library of MaxCut instances." Stanford University. https://web.stanford.edu/~yyye/yyye/Gset/

[12] Mittelmann, H. D. "Benchmarks for Optimization Software." Arizona State University, continuously updated. https://plato.asu.edu/bench.html

[13] Furini, F. et al. "QPLIB: A Library of Quadratic Programming Instances." Mathematical Programming Computation, 11, 237–265, 2019. https://link.springer.com/article/10.1007/s12532-018-0147-4

[14] The Quantum Insider. "Anduril and Davidson Work with D-Wave on Quantum-Assisted Defense Planning." January 2026. https://thequantuminsider.com/

[15] Chandarana, P. et al. "The Quest for Quantum Advantage in Combinatorial Optimization: End-to-end Benchmarking." arXiv:2603.13607, March 2026. https://arxiv.org/abs/2603.13607

[16] Denchev, V. S. et al. "What is the computational value of finite-range tunneling?" Physical Review X, 6(3), 031015, 2016. https://journals.aps.org/prx/abstract/10.1103/PhysRevX.6.031015

[17] Könz, M. S. et al. "Embedding overhead scaling of optimization problems in quantum annealing." PRX Quantum, 2(4), 040322, 2021. https://journals.aps.org/prxquantum/abstract/10.1103/PRXQuantum.2.040322

[18] Fixstars Amplify. SDK and platform documentation. https://amplify.fixstars.com/en/

---

*End of Part 5 — Benchmarking Methodology*
*Total scope: 7 questions answered (5.1–5.7), covering how to measure and compare solver performance rigorously and fairly.*