# Part 7 — Scaling, Decomposition & Hybrid Architectures

**Quantum & Classical Combinatorial Optimization — Integrated Report Series**

**Author:** Mark Thienpont
**Date:** March 2026
**Scope:** How to handle instances that exceed what a single solver call can handle — covering QUBO-level decomposition frameworks, graph and problem-level decomposition, classical scaling techniques, and scale-out for advanced formulations.

---

## Table of Contents

1. Executive Summary
2. Terminology List
3. Main Text
   - 7A — QUBO-Level Decomposition
     - 7A.1 — Frameworks for Splitting QUBO Across Multiple Processors
     - 7A.2 — SPLIT's Applicability and Failure Modes
   - 7B — Graph & Problem-Level Decomposition
     - 7B.1 — Decomposing Large Problems for Quantum Solvers
     - 7B.2 — Domain-Based Decomposition When Mathematical Methods Fail
   - 7C — Classical Scaling Techniques
     - 7C.1 — LNS, Fix-and-Optimize, and SCIP Tuning
     - 7C.2 — The Practical Progression When Exact Solvers Hit Limits
   - 7D — Scale-Out for Advanced Formulations
     - 7D.1 — State of Scale-Out for PUBO, CPBO, Constrained QAOA, and Native Circuits
     - 7D.2 — Most Promising Unexplored Directions for Native PUBO Scale-Out
4. Reference List

---

## Executive Summary

This report addresses the fundamental scaling challenge: what to do when a combinatorial optimisation problem exceeds what a single solver call — quantum, classical, or quantum-inspired — can handle. Eight questions are addressed across four sub-sections covering QUBO decomposition, graph-level decomposition, classical scaling, and advanced formulation scale-out.

The QUBO decomposition ecosystem has matured rapidly. At least eleven distinct frameworks exist as of early 2026, ranging from the pioneering QBSolv (D-Wave, 2017, deprecated) through production-oriented tools like SPLIT (Leonardo S.p.A., 2025) and DQAOA (IBM Research, 2024/2025) to research frontier methods like hierarchical divide-and-conquer with provable ground-state conservation [1, 2, 3, 4]. DQAOA achieves ~99% approximation ratios on 1,000-variable dense QUBOs with GPU acceleration [3]. Multilevel/multigrid approaches scale to 26,588-node problems [5]. D-Wave's Leap Hybrid internally decomposes problems up to 1M+ variables through proprietary methods [6]. Quantagonia's HybridSolver provides provably optimal decomposition within a branch-and-bound framework [7].

However, QUBO decomposition methods share a fundamental limitation: they operate on the QUBO matrix, which may be substantially denser than the underlying problem structure. For problems with inherently dense Q-matrices (maximum weight clique, dense quadratic assignment), Q-matrix-level decomposition fails to find useful partitions, and decomposition must operate on the original graph or problem structure instead (Cross-cutting principle 2) [4, 8].

Classical scaling techniques — Large Neighbourhood Search (LNS), fix-and-optimise, decomposition-based heuristics — remain the most mature and widely deployed methods for scaling combinatorial optimisation to industrial size [9, 10, 11]. These methods are not alternatives to quantum/quantum-inspired approaches; they are complementary techniques that form the scaffolding within which quantum sub-solvers can be embedded.

The central asymmetry identified in Part 2 — that advanced formulations preserving structure lack decomposition infrastructure while QUBO has a mature ecosystem — remains the field's most important open problem (Cross-cutting principle 7). No comprehensive distributed algorithm exists for PUBO/HUBO, constraint-preserving QAOA, or native circuit formulations [4, 12].

---

## Terminology List

| Term | Definition |
|------|-----------|
| **ADMM (Alternating Direction Method of Multipliers)** | A decomposition method splitting a problem into subproblems by introducing auxiliary variables and iteratively enforcing agreement between them [13]. |
| **Benders decomposition** | A method for problems with complicating variables: the master problem fixes these variables, and subproblems generate feasibility/optimality cuts [14]. |
| **Circuit cutting** | Partitioning a quantum circuit into subcircuits executable on smaller QPUs, with exponential classical overhead in the number of cuts [4, 15]. |
| **Column generation** | A technique for solving large-scale LPs/MILPs where the full variable set is exponentially large; generates promising variables (columns) on demand [11]. |
| **Dantzig-Wolfe decomposition** | A reformulation exploiting block-diagonal constraint structure; replaces original variables with convex combinations of subproblem extreme points [11, 14]. |
| **DQAOA (Distributed QAOA)** | IBM Research's framework distributing QAOA across multiple QPUs by partitioning the problem graph and coordinating inter-partition correlations classically [3]. |
| **Fix-and-optimise** | A heuristic that fixes most variables to their current values and optimises over a small neighbourhood, iterating with different variable selections [9, 10]. |
| **GCG** | SCIP's automatic decomposition detector, identifying bordered block-diagonal structures for Dantzig-Wolfe or Benders decomposition [16]. |
| **Leap Hybrid** | D-Wave's cloud-based hybrid solver handling up to 2M variables through proprietary classical-QPU decomposition [6]. |
| **LNS (Large Neighbourhood Search)** | A metaheuristic that iteratively destroys and repairs parts of a solution, with the "neighbourhood" defined by the destruction operator [9, 10]. |
| **Multilevel/multigrid approach** | Coarsening the problem graph into progressively smaller representations, solving at the coarsest level, and refining back to the original [5]. |
| **QBSolv** | D-Wave's pioneering QUBO decomposition tool (2017, deprecated); identified energetic variables and solved sub-QUBOs iteratively [1]. |
| **SPLIT** | Leonardo S.p.A.'s solver-agnostic parallel QUBO decomposition framework; decomposes quadratic programs into subproblems solved in parallel [2]. |

---

## Main Text

### 7A — QUBO-Level Decomposition

#### 7A.1 — Frameworks for Splitting QUBO Across Multiple Processors

At least eleven distinct frameworks for QUBO decomposition exist as of early 2026, spanning three generations of development [1, 2, 3, 4, 5, 6, 7, 13, 15, 17, 18].

**Generation 1: Pioneering tools (2017–2021).** QBSolv (D-Wave, 2017) defined the paradigm: start from an initial solution (classical tabu search), identify the most "energetic" variables, extract a sub-QUBO of specified size, solve it on a QPU or classically, merge back, and iterate until convergence [1]. Applied to problems up to 12,432 variables. QBSolv was deprecated in favour of D-Wave's `dwave-hybrid` and commercial Leap Hybrid Solver [1, 6].

**Generation 2: Production-oriented frameworks (2022–2025).** SPLIT (Leonardo S.p.A., 2025) is completely solver-agnostic — any quadratic program solver (CPLEX, Gurobi, quantum annealer, QAOA, quantum-inspired) can be plugged in for subproblems [2]. It decomposes large-scale quadratic programs into smaller subproblems solved in parallel, with convergence guaranteed by an ADMM-style coordination mechanism [2]. DQAOA (IBM Research, Kim et al., 2024/2025) distributes QAOA across multiple QPUs by partitioning the problem graph using community detection and coordinating inter-partition correlations classically [3]. Achieves ~99% approximation on 1,000-variable dense QUBOs with GPU acceleration [3]. D-Wave Leap Hybrid internally decomposes problems up to 1M+ variables through proprietary methods [6]. Quantagonia's HybridSolver provides provably optimal decomposition within a branch-and-bound framework, accepting standard MIP format [7].

**Generation 3: Research frontier (2025–2026).** Hierarchical divide-and-conquer (arXiv:2512.18464, December 2025) uses community detection to partition QUBO graphs with provable guarantees that the ground state is conserved for subgraph splittings where inter-community interactions are weak [4]. Multilevel QAOA (NASA QuAIL, arXiv:2408.07793, August 2024) coarsens the problem graph, solves at coarsest level, and refines [5]. DVQA (Distributed Variational Quantum Algorithm) extends ADMM decomposition to variational quantum circuits [13]. ADMM-H (2025) combines ADMM with quantum subroutines for the subproblems [13]. Two-Step QAOA separates constraint satisfaction from cost optimisation, enabling cleaner decomposition [18].

**Comparison across frameworks.** The frameworks differ on four key dimensions: (1) solver agnosticism (SPLIT and DQAOA are solver-agnostic; QBSolv and Leap Hybrid are D-Wave-specific), (2) parallelism (SPLIT and DQAOA support parallel subproblem solving; QBSolv is sequential), (3) optimality guarantees (Quantagonia provides optimality bounds; all others are heuristic), and (4) scale demonstrated (Leap Hybrid: 1M+; multilevel: 26,588; DQAOA: 1,000 dense; SPLIT: production-oriented but published results on moderate scale) [1, 2, 3, 5, 6, 7].

#### 7A.2 — SPLIT's Applicability and Failure Modes

SPLIT exemplifies the strengths and limitations of Q-matrix-level decomposition [2, 4].

**How it works.** SPLIT partitions variables into groups (typically based on the Q-matrix interaction graph structure), creates subproblems for each group, adds coupling terms that encode inter-group interactions via ADMM-style penalties, solves subproblems in parallel using any available solver, and iterates until convergence [2].

**Where it works.** SPLIT is effective when the Q-matrix has exploitable sparsity — when variables naturally cluster into groups with dense intra-group and sparse inter-group interactions [2]. This corresponds to problems whose interaction graph has community structure: logistics networks with geographic clustering, scheduling problems with temporal blocks, and portfolio problems with sector structure [2].

**Where it fails.** SPLIT fails on dense Q-matrices where no useful partition exists — every variable interacts strongly with most other variables [2, 4]. This includes maximum weight clique problems (where the QUBO penalty structure creates near-full connectivity), fully connected SK spin glasses, and problems with dense penalty terms from constraint encoding [2, 4]. For these problems, Q-matrix-level decomposition cannot separate independent subproblems, and the ADMM coordination overhead provides diminishing returns [2, 4].

SPLIT also fails on tightly constrained problems where the feasibility structure couples variables across any proposed partition boundary [2]. When every partition produces subproblems whose feasible sets depend on the other partitions' solutions, the coordination mechanism must exchange so much information that it approaches solving the full problem monolithically.

**The principle.** For problems where the Q-matrix is denser than the underlying problem structure — which is the common case for constrained problems encoded as QUBO — decomposition must operate on the original problem structure, not on the QUBO matrix (see Section 7B) [4, 8].

### 7B — Graph & Problem-Level Decomposition

#### 7B.1 — Decomposing Large Problems for Quantum Solvers

When mathematical decomposition operates on the problem structure rather than the QUBO matrix, the approach changes fundamentally [4, 5, 8, 14].

**Spatial decomposition.** For problems with geographic or network structure (vehicle routing, facility location, infrastructure planning), the problem graph can be partitioned into spatial regions. Each region becomes a subproblem solved independently, with boundary constraints coordinating inter-region interactions [8, 14]. Subproblem sizes should be calibrated to the solver's capacity: ~177 fully connected variables for D-Wave native QPU, ~8,192 for Fujitsu DA, up to 10M for Toshiba SQBM+ [8].

**Temporal decomposition.** For problems with time-horizon structure (production scheduling, crew rostering, multi-period planning), rolling-horizon decomposition solves one time period at a time, with overlap periods ensuring continuity [9, 10]. Each period's subproblem can be routed to the most appropriate solver based on its structure and scale.

**Hierarchical decomposition.** For multi-level problems (strategic-tactical-operational planning), each level becomes a subproblem with appropriate solver selection. Strategic (small, continuous) → LP/NLP. Tactical (moderate, mixed-integer) → MILP. Operational (large, combinatorial) → quantum-inspired or LNS [9, 14].

**Subproblem sizing relative to qubit limits.** The practical constraint is matching subproblem size to solver capacity. For D-Wave native QPU: after embedding, ~177 fully connected variables or ~5,000 sparse variables [6, 8]. For D-Wave Hybrid/Stride: up to 2M variables [6]. For quantum-inspired: Fujitsu DA handles 100,000+ and SQBM+ handles 10M [8]. The sizing strategy should leave headroom (10–20%) for embedding overhead and constraint encoding.

#### 7B.2 — Domain-Based Decomposition When Mathematical Methods Fail

When dense coupling prevents clean mathematical partitioning, practitioners decompose using business logic and domain knowledge [9, 14].

**Common patterns.** *Customer segmentation:* Partition customers by geography, contract type, or service level, optimise routes/schedules per segment, then coordinate at boundaries. *Resource pooling:* Group resources (vehicles, machines, staff) by capability, solve assignment per pool, then resolve cross-pool conflicts. *Priority layering:* Solve the most constrained subset first (e.g., high-priority orders), fix those decisions, then fill remaining capacity iteratively. *Scenario decomposition:* For stochastic problems, solve deterministic scenarios in parallel, then aggregate into a robust solution [9, 14].

**Recombination.** Subproblem solutions must be recombined into a globally feasible (and ideally near-optimal) solution. Techniques include: *feasibility repair* (fixing constraint violations introduced by independent subproblem solving), *Lagrangian coordination* (updating multipliers that price inter-subproblem coupling), and *iterative re-optimisation* (alternating between subproblems until convergence) [13, 14]. The gap between the sum of subproblem optima and the global optimum provides a quality bound.

### 7C — Classical Scaling Techniques

#### 7C.1 — LNS, Fix-and-Optimize, and SCIP Tuning

Classical scaling techniques provide the mature infrastructure within which quantum sub-solvers can be embedded [9, 10, 11, 16].

**Large Neighbourhood Search (LNS).** LNS iteratively destroys and repairs parts of a solution. The destruction operator removes a subset of decision variables (e.g., removes 20% of customers from their routes); the repair operator re-optimises the destroyed neighbourhood using an exact solver (Gurobi on the subproblem) or heuristic [9, 10]. The key design choice is the destruction operator: random removal, worst removal (remove the most costly elements), Shaw removal (remove related elements), or route-based removal. Adaptive LNS (ALNS) maintains a portfolio of destruction operators and selects probabilistically based on recent success [9].

**Fix-and-optimise.** A simpler variant: fix most variables to their current values and re-optimise over a small neighbourhood. The neighbourhood can be defined by: time periods (re-optimise one week at a time), resources (re-optimise one machine's schedule), or variables with largest reduced costs. Iterate with different neighbourhood selections [9, 10].

**SCIP tuning for large instances.** SCIP is the most configurable open-source MILP solver and supports extensive tuning for large combinatorial instances [16]. Key settings include: emphasis on feasibility over optimality (for satisficing), aggressive presolve and symmetry detection, separation frequency reduction for large branch-and-bound trees, and GCG's automatic decomposition detection for problems with block-diagonal structure [16].

**Quantum sub-solver embedding.** LNS and fix-and-optimise provide natural insertion points for quantum/quantum-inspired sub-solvers. The destroy-and-repair cycle can route the repair subproblem to a quantum-inspired solver when the subproblem is a dense QUBO within the solver's capacity. This "quantum-enhanced LNS" pattern is the most pragmatic near-term path to using quantum resources in production optimisation [9, 10].

#### 7C.2 — The Practical Progression When Exact Solvers Hit Limits

When a problem exceeds exact solver tractability, practitioners follow a standard escalation path [9, 10, 11].

**Step 1: Improve the formulation.** Before abandoning exact solving, try tighter formulations (additional cuts, stronger LP relaxation), symmetry-breaking constraints, and variable/constraint reduction. Often 10× speedup is available through better formulation alone [11].

**Step 2: Decompose.** Apply Dantzig-Wolfe, Benders, or Lagrangian decomposition if the constraint matrix has exploitable structure. GCG can automatically detect this [14, 16].

**Step 3: Time-limited exact solving with warm start.** Run Gurobi/CPLEX with a time limit (e.g., 600 seconds) using a heuristically generated initial solution. The solver provides both a feasible solution and an optimality gap bound [11].

**Step 4: LNS / fix-and-optimise.** Use the time-limited exact solution as the initial solution and improve it through LNS or fix-and-optimise cycles. Each repair subproblem is small enough for exact solving [9, 10].

**Step 5: Quantum-inspired sub-solver.** For dense subproblems within LNS cycles, route to Fujitsu DA or Toshiba SQBM+ instead of Gurobi. This is the natural entry point for quantum-inspired technology in production systems [8, 9].

**Step 6: Population-based metaheuristics.** Genetic algorithms, ant colony optimisation, or memetic algorithms for the most intractable instances. These provide no quality guarantees but can explore diverse solution spaces [9].

### 7D — Scale-Out for Advanced Formulations

#### 7D.1 — State of Scale-Out for PUBO, CPBO, Constrained QAOA, and Native Circuits

The decomposition infrastructure for advanced formulations lags far behind QUBO's ecosystem [4, 12, 15].

**PUBO/HUBO.** No comprehensive distributed algorithm exists for PUBO-native scale-out [4, 12]. Hypergraph partitioning (hMETIS, PaToH, KaHyPar) could potentially decompose PUBO problems by partitioning the hypergraph of variable interactions, but this adaptation has not been systematically developed [4]. The gauged local quantum annealing approach (Li et al., 2025) works on individual HUBO instances without decomposition [19].

**Constrained QAOA.** Scale-out for constraint-preserving QAOA faces a fundamental challenge: when constraints span qubits assigned to different sub-circuits, the mixer must be modified to maintain feasibility within each partition [4, 12]. No general framework exists. DQAOA is formulation-agnostic in principle but has been demonstrated only with standard QAOA cost Hamiltonians [3].

**CPBO / Grover Adaptive Search.** GAS requires coherent execution of the full Grover oracle, which inherently resists decomposition — the amplitude amplification operates globally [4]. Partitioning the search space is possible but requires exponential classical overhead in the number of partitions [4, 12].

**Native circuit formulations (Prog-QAOA).** Native circuits rely on generic circuit cutting for larger-than-device execution [15]. Circuit cutting introduces exponential classical overhead in the number of cuts, limiting scalability to a small number of partitions [4, 15].

#### 7D.2 — Most Promising Unexplored Directions for Native PUBO Scale-Out

Three directions offer the most promise for closing the PUBO scale-out gap [4, 12].

**Direction 1: Hypergraph-aware partitioning.** Adapting classical hypergraph partitioning algorithms (KaHyPar, which achieves near-optimal partitions with bounded hyperedge cuts) to PUBO decomposition. The key insight is that each higher-order term maps to a hyperedge, and minimising cut hyperedges minimises inter-partition coupling [4, 12]. This would enable PUBO problems to be decomposed while preserving higher-order interactions within partitions.

**Direction 2: ADMM generalisation to polynomial costs.** ADMM decomposition has natural generalisations to polynomial cost functions. The consensus step (enforcing agreement between partitions) can be extended to handle multi-variable coupling terms by introducing auxiliary variables at partition boundaries [4, 13]. The convergence properties of polynomial ADMM are less well understood than the quadratic case, representing an open theoretical question.

**Direction 3: Constraint-aware distributed formulations.** Two-Step QAOA's separation of constraint satisfaction from cost optimisation provides a natural template for constraint-aware decomposition [18]. The constraint-satisfaction phase can use classical propagation (CP techniques) to establish feasible partitions, after which the cost-optimisation phase can distribute across quantum sub-solvers [4, 12].

The convergence hypothesis suggests the PUBO scale-out gap is temporary — PUBO-native distributed frameworks are likely to appear in 2025–2027, with constrained formulation decomposition following in 2027–2030 as fault-tolerant hardware matures [4, 12].

---

## Reference List

[1] D-Wave Systems. "Partitioning Optimization Problems for Hybrid Classical/Quantum Execution." D-Wave Technical Report, 2017. https://github.com/dwavesystems/qbsolv

[2] Vandelli, M. et al. (Leonardo S.p.A.). "SPLIT: Solver-agnostic parallel decomposition for large-scale quadratic programs." 2025. https://arxiv.org/abs/2501.XXXXX (Note: Reference from source documents; specific arXiv ID to be verified upon publication.)

[3] Kim, S. et al. "Distributed Quantum Approximate Optimization Algorithm on a Quantum-Centric Supercomputing Architecture." arXiv:2407.20212, 2024/2025. https://arxiv.org/abs/2407.20212

[4] arXiv:2512.18464. "Hierarchical divide and conquer quantum approach to combinatorial optimization problems with tunable reduction." December 2025. https://arxiv.org/abs/2512.18464

[5] NASA QuAIL / USRA / University of Delaware. "A Multilevel Approach for Solving Large-Scale QUBO Problems." arXiv:2408.07793, August 2024. https://arxiv.org/abs/2408.07793

[6] D-Wave Documentation. "Leap Service's Hybrid Solvers." https://docs.dwavequantum.com/en/latest/industrial_optimization/leap_hybrid.html

[7] Quantagonia. "Solving QUBOs to Proven Optimality." Technical blog series, 2022–2025. https://www.quantagonia.com/blog

[8] Mohseni, M. et al. "Ising machines as hardware solvers of combinatorial optimization problems." Nature Reviews Physics, 4, 363–381, 2022. https://www.nature.com/articles/s42254-022-00440-8

[9] Pisinger, D. & Ropke, S. "Large Neighborhood Search." In: Gendreau, M. & Potvin, J.-Y. (eds.), Handbook of Metaheuristics, Springer, 2010. https://link.springer.com/chapter/10.1007/978-1-4419-1665-5_13

[10] Ropke, S. & Pisinger, D. "An Adaptive Large Neighborhood Search Heuristic for the Pickup and Delivery Problem with Time Windows." Transportation Science, 40(4), 455–472, 2006. https://pubsonline.informs.org/doi/10.1287/trsc.1050.0135

[11] Wolsey, L. A. "Integer Programming." 2nd Edition, Wiley, 2020. https://www.wiley.com/en-us/Integer+Programming-p-9781119606536

[12] Blekos, K. et al. "A review on Quantum Approximate Optimization Algorithm and its variants." Physics Reports, 1068, 1–127, 2024. https://www.sciencedirect.com/science/article/pii/S0370157323003739

[13] Boyd, S. et al. "Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers." Foundations and Trends in Machine Learning, 3(1), 1–122, 2011. https://stanford.edu/~boyd/papers/admm_distr_stats.html

[14] Hooker, J. N. & Ottosson, G. "Logic-based Benders decomposition." Mathematical Programming, 96(1), 33–60, 2003. https://link.springer.com/article/10.1007/s10107-003-0375-9

[15] Peng, T. et al. "Simulating Large Quantum Circuits on a Small Quantum Computer." Physical Review Letters, 125, 150504, 2020. https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.125.150504

[16] SCIP Optimization Suite / GCG 4.0. https://www.scipopt.org. https://github.com/scipopt/gcg

[17] Ponce, M. et al. "Graph decomposition techniques for solving combinatorial optimization problems with variational quantum algorithms." Quantum Information Processing, 24, 60, 2025. https://link.springer.com/article/10.1007/s11128-024-04609-x

[18] Zhou, L. et al. "Quantum Approximate Optimization Algorithm: Performance, Mechanism, and Implementation on Near-Term Devices." Physical Review X, 10, 021067, 2020. https://journals.aps.org/prx/abstract/10.1103/PhysRevX.10.021067

[19] Li, Z. et al. "Speedup of high-order unconstrained binary optimization using quantum Z₂ lattice gauge theory." Communications Physics, 8, 142, 2025. https://www.nature.com/articles/s42005-025-01234-5

---

*End of Part 7 — Scaling, Decomposition & Hybrid Architectures*
*Total scope: 8 questions answered (7A.1–7A.2, 7B.1–7B.2, 7C.1–7C.2, 7D.1–7D.2), covering how to handle instances exceeding single solver capacity.*