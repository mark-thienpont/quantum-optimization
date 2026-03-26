# Global Summary — Quantum & Classical Combinatorial Optimization

**Integrated Report Series — Executive Synthesis**

**Author:** Mark Thienpont
**Date:** March 2026
**Scope:** A standalone synthesis of the full research programme — 61 questions across 8 thematic areas — distilling the key findings into a coherent narrative for readers who may not consult the individual Part reports.

---

## Table of Contents

1. Executive Summary
2. Terminology List
3. The Eight Cross-Cutting Principles
4. The Landscape: What Exists and What Works
5. The Encoding Question: What Is Lost in Translation
6. Preprocessing and Scale-Out
7. Benchmarking: How to Know What Actually Works
8. The Complexity-Theoretic Reality
9. Strategic Guidance: Design Classically, Prepare for Quantum
10. Maturity Timeline
11. Reference List

---

## 1. Executive Summary

This document synthesises the findings of an eight-part research programme examining the state of the art in quantum and classical combinatorial optimisation as of early 2026. The programme covered 61 questions across mathematical foundations, problem formulation, preprocessing, the solver landscape, benchmarking methodology, scaling and decomposition, the ecosystem of actors and production deployments, and communication strategy.

Eight cross-cutting principles emerged from the analysis and form the backbone of this synthesis. The most consequential finding is that no quantum computer has demonstrated a commercially relevant speedup over best-in-class classical methods for any real-world optimisation problem (Principle 3). However, quantum-inspired hardware — Fujitsu Digital Annealer, Toshiba SQBM+, and NEC Vector Annealing — is production-ready today for dense combinatorial optimisation at scale (Principle 4), and the convergence on structured variable types (list, set, disjoint-list) by both D-Wave's Stride and Hexaly represents the most important modelling development in the field (Principle 5).

The strategic posture recommended for practitioners is: design your optimisation pipeline classically using the best formulation and solver for each problem; build the interface layer so quantum-inspired or quantum sub-solvers can substitute at the QUBO or structured-variable level when they demonstrably improve outcomes; and monitor the quantum roadmap without betting production workflows on unproven quantum advantage (Principle 8).

---

## 2. Terminology List

| Term | Definition |
|------|-----------|
| **Barren plateau** | A phenomenon in variational quantum algorithms where cost function gradients vanish exponentially with system size, stalling optimisation [1, 2]. |
| **BQP** | Bounded-Error Quantum Polynomial Time; the complexity class of problems solvable by a quantum computer in polynomial time [3]. |
| **CP-SAT** | Google's hybrid solver combining Constraint Programming, SAT-style clause learning, and LP relaxation; gold medallist at MiniZinc Challenge 2018-2025 [4]. |
| **Digital Annealer (DA)** | Fujitsu's CMOS-based ASIC for QUBO solving; four generations from 1,024 to 100,000+ fully connected variables [5]. |
| **Disjoint-list collection** | A partition of n elements into m ordered sequences; eliminates the n-squared binary-variable explosion in routing problems [6, 7]. |
| **Hexaly** | Commercial multi-paradigm solver (formerly LocalSolver); 400+ enterprise customers; automatic cross-paradigm selection [8]. |
| **Ising model** | A physics model of interacting binary spins; mathematically equivalent to QUBO [9, 10]. |
| **LNS (Large Neighbourhood Search)** | A metaheuristic iteratively destroying and repairing parts of a solution; the primary classical scaling technique [11]. |
| **List variable** | An ordered permutation of n elements; a single list variable replaces O(n-squared) binary variables for sequencing problems [6, 7]. |
| **MILP** | Mixed-Integer Linear Programming; the most widely used paradigm in operations research [12, 13]. |
| **MWIS** | Maximum Weight Independent Set; NP-hard graph problem central to scheduling and conflict resolution [14]. |
| **NISQ** | Noisy Intermediate-Scale Quantum; current era of quantum devices without fault tolerance [1, 15]. |
| **OGP (Overlap Gap Property)** | A structural property of random optimisation problems that provably limits QAOA and other local algorithms [16]. |
| **QAOA** | Quantum Approximate Optimization Algorithm; the primary gate-based algorithm for combinatorial optimisation [17]. |
| **QPBO** | Quadratic Pseudo-Boolean Optimisation; the standard tool for QUBO preprocessing via roof duality [18, 19]. |
| **QUBO** | Quadratic Unconstrained Binary Optimisation; the native input format for quantum annealers and quantum-inspired hardware [9, 10]. |
| **Quantum annealing** | A quantum computing approach finding low-energy states by slowly evolving a quantum system toward the problem Hamiltonian [10, 20]. |
| **Quantum-inspired hardware** | Classical hardware architectures (ASICs, GPUs, FPGAs) implementing algorithms inspired by quantum mechanics for QUBO solving [21]. |
| **SQBM+** | Toshiba's Simulated Quantum Bifurcation Machine Plus; scales to 10 million variables [22, 23]. |
| **Set variable** | An unordered subset from a universe; used for bin-packing and selection problems [6, 7]. |
| **Stride** | D-Wave's nonlinear-program hybrid solver supporting structured variable types via DAG-based formulation [6, 7]. |
| **TTS** | Time-to-Solution; wall-clock time to find the optimal solution with target probability (typically 99%) [21, 24]. |

---

## 3. The Eight Cross-Cutting Principles

**Principle 1 -- Sparse QUBO = wrong regime for Ising machines.** This is a fundamental mismatch, not a tuning issue. Quantum annealers, digital annealers, and all Ising machine variants are architecturally optimised for dense, fully connected coupling. Sparse QUBO instances do not benefit from the parallelism these architectures provide, and classical solvers exploiting sparsity will outperform [5, 21]. *(For the full analysis, see Part 4B.3.)*

**Principle 2 -- QUBO encoding destroys exploitable structure.** The constraint hierarchies, symmetry groups, decomposition boundaries, and variable-type semantics that make classical MIP solvers efficient are flattened into a monolithic Q-matrix during QUBO encoding. This is the documented primary reason why classical MIP solvers maintain their competitive advantage [15, 25]. *(For the full analysis, see Part 2, Sections 2.2 and 2.8.)*

**Principle 3 -- No demonstrated quantum advantage for optimisation (early 2026).** No quantum approach -- quantum annealing, QAOA, or hybrid -- has demonstrated a sustained, commercially relevant speedup over best-in-class classical methods for any real-world combinatorial optimisation problem. The D-Wave scaling advantage result (Munoz-Bauza and Lidar, PRL 2025) pertains to approximate optimisation on crafted 2D spin-glass problems, not to industrial optimisation [20, 26]. *(For the full analysis, see Part 1, Section 1.2 and Part 4C.1.)*

**Principle 4 -- Quantum-inspired hardware is the near-term realistic option.** Fujitsu DA (100,000+ variables), Toshiba SQBM+ (10 million variables), and NEC VA (300,000 bits) are production-ready for dense QUBO-native combinatorial optimisation today. They outperform both quantum paradigms on practical problems [5, 21, 22, 23, 27]. *(For the full platform-by-platform analysis, see Part 4B.)*

**Principle 5 -- Structured variable types are the key encoding insight.** The convergence on list, set, and disjoint-list variables by both D-Wave's Stride and Hexaly eliminates the n-squared binary-variable explosion that cripples MILP and QUBO on routing, scheduling, and assignment problems. Every state in the search space is feasible by construction [6, 7, 8]. *(For the full analysis, see Part 2, Section 2.4.)*

**Principle 6 -- Markowitz portfolio optimisation is the reference structural analogy.** The Markowitz mean-variance model is inherently a dense quadratic problem where the covariance matrix couples every asset to every other. This is the regime where QUBO encoding destroys the least information and quantum-inspired hardware operates natively [6, 7]. *(See Part 2, Section 2.8.)*

**Principle 7 -- The formulation-decomposition trade-off is the central barrier.** Advanced formulations (constraint-preserving QAOA, PUBO/HUBO, Prog-QAOA) preserve problem structure but lack decomposition infrastructure for production-scale deployment. QUBO benefits from a mature ecosystem of 11+ decomposition frameworks. Resolving this asymmetry is the field's most important open problem [28, 29, 30]. *(See Part 2, Section 2.7 and Part 7D.)*

**Principle 8 -- Design classically, prepare for quantum.** Use classical MIP solvers as the production workhorse. Build the pipeline with interface points where quantum-inspired or quantum sub-solvers can substitute. Monitor the quantum roadmap, but do not commit production workflows to quantum-dependent architectures until reproducible evidence demonstrates sustained advantage [15, 21, 26]. *(See Part 9.)*

---

## 4. The Landscape: What Exists and What Works

### 4.1 -- The Paradigm Hierarchy

Mathematical optimisation encompasses over twenty distinct paradigms forming a nested hierarchy [12, 13]. LP is the foundation; MILP extends it with integrality constraints; CP handles logical structure; QUBO provides the Ising machine interface; gate-based algorithms (QAOA, VQE) operate through variational circuits [12, 13, 17]. The most powerful modern solvers combine paradigms: CP-SAT integrates CP, SAT, and LP; Stride fuses quantum annealing with classical MILP and NLP; Hexaly selects from eight classical paradigms automatically [4, 6, 8]. Fully automatic cross-paradigm orchestration remains 10+ years away [31, 32]. *(See Part 1, Section 1.1 and Part 4D.)*

### 4.2 -- The Solver Hierarchy

A clear five-tier hierarchy emerges from benchmark integration [21, 15, 5, 22]:

**Tier 1: Classical exact solvers (Gurobi, CPLEX).** Dominate constrained problems with provable optimality. Default for problems within tractable range (~3,000 sparse or ~200 dense variables) [12, 13, 33].

**Tier 2: Quantum-inspired hardware (Fujitsu DA, Toshiba SQBM+).** Strongest for large-scale dense optimisation -- 8,000 to 10 million variables with full connectivity [5, 21, 22, 23, 27].

**Tier 3: D-Wave quantum annealing (hybrid).** Competitive for QUBO/Ising problems via Stride. The 2025 scaling advantage result is a genuine milestone. Hybrid handles up to 2M variables [6, 20, 26].

**Tier 4: Classical heuristics (SA, PT-ICM).** Universal baseline -- free, portable, scaling to millions [21].

**Tier 5: Gate-based (QAOA, VQE).** Currently weakest, limited to ~56-156 variables. Five theoretical barriers. But the only path to fault-tolerant quantum computing [1, 2, 15, 16, 17, 34]. *(See Part 4.)*

### 4.3 -- The Production Reality

Only about a dozen organisations worldwide run quantum or quantum-inspired applications in genuine production. Every confirmed case solves combinatorial optimisation [35, 36, 37].

D-Wave: Ford Otosan (83% scheduling improvement), NTT DOCOMO (27 hours to 40 seconds), Pattison Food Group (80% effort reduction), SavantX/Port of LA (continuous operations) [35, 36].

Quantum-inspired: NEC Fielding (2 hours to 12 minutes), Toyota Tsutsumi (production sequencing), Nitori (last-mile delivery) [35, 36].

Japan is disproportionately represented (4 of ~12 deployments). Toshiba SQBM+ has no named production reference after four years of availability [35]. *(See Part 8B.)*

---

## 5. The Encoding Question: What Is Lost in Translation

QUBO dominance rests on a triple alignment: binary qubits, pairwise couplings, ground-state search [9, 10]. This is historically contingent, not theoretically inevitable [15, 17].

QUBO encoding destroys four categories of structure: constraint hierarchies, variable semantics, symmetries, and decomposition boundaries [15, 25]. Krol et al. (2023) directly demonstrated Gurobi outperforming DA and D-Wave when native MIP versus QUBO formulations were compared (Principle 2) [25].

Six alternative formulations preserve structure: XY-mixer QAOA [38, 39], FlexQAOA [40], FALQON-C [41], Choco-Q [42], GAS for CPBO [43, 44], and Prog-QAOA [45]. All face Principle 7: they lack decomposition infrastructure.

The key insight is structured variables (Principle 5): a 1,000-city, 50-vehicle routing problem drops from 50 million binary variables to 50 list variables totalling 1,000 elements -- every state feasible by construction [6, 7, 8]. *(See Part 2.)*

---

## 6. Preprocessing and Scale-Out

Preprocessing should proceed in layers: graph-level reductions first (50-90% size reduction typical), then QUBO-level (roof duality/QPBO, probing), then solver submission [14, 18, 19]. For dense problems, decomposition must operate on the original graph, not the Q-matrix (Principle 2) [14, 18].

Eleven QUBO decomposition frameworks exist, from QBSolv (deprecated) through DQAOA (~99% on 1,000 dense variables) to Leap Hybrid (1M+) [28, 29, 30, 46, 47].

Classical scaling (LNS, fix-and-optimise) provides the scaffold for quantum sub-solver integration. The "quantum-enhanced LNS" pattern is the most pragmatic near-term path [11, 28]. *(See Parts 3 and 7.)*

---

## 7. Benchmarking: How to Know What Actually Works

TTS at 99% is the standard metric, but D-Wave's three overhead milestones span orders of magnitude [21, 24]. Speedup must be classified as per-instance, constant, or scaling -- only scaling qualifies as genuine advantage [21, 24, 26].

Six pitfalls invalidate comparisons: weak baselines, incomplete time accounting, cherry-picked instances, mismatched formulations, ignored embedding overhead, and hyperparameter favouritism [21, 24, 26].

Three critical missing experiments: (1) controlled cross-paradigm industrial benchmark, (2) systematic QUBO encoding penalty measurement, (3) quantum-inspired vs QAOA head-to-head [21]. *(See Part 5.)*

---

## 8. The Complexity-Theoretic Reality

NP is widely conjectured not contained in BQP. Bennett et al. (1997) proved quantum computers cannot solve NP in time o(2^(n/2)) relative to a random oracle [3]. Grover's quadratic speedup is provably optimal and insufficient to overcome the ~10^6x gate-speed disadvantage [3, 15, 21].

Gate-based quantum optimisation faces five barriers: barren plateaus [1, 2], OGP [16], noise-depth trade-off [1, 34], classical simulability [48], and no fault tolerance [15, 49]. Several are fundamental mathematical limitations, not engineering challenges (Principle 3). *(See Part 1, Section 1.4.)*

---

## 9. Strategic Guidance: Design Classically, Prepare for Quantum

### 9.1 -- The Five-Dimensional Use Case Model

Five dimensions determine quantum-inspired suitability: (1) combinatorial nature, (2) sufficient scale, (3) dense coupling (Principle 1), (4) recurrence, (5) business value sensitivity [21, 35]. *(See Part 9, Section 9.2.)*

### 9.2 -- The Abandoned Problem Opportunity

The highest-value opportunity is reopening problems organisations stopped trying to solve -- problems relegated to manual heuristics because classical tools could not handle full complexity. Many are dense combinatorial problems in the quantum-inspired sweet spot [35, 36]. Identification signals: manual planning despite rich data, fixed rules where flexibility adds value, independent optimisation of coupled systems [35]. *(See Part 9, Section 9.3.)*

### 9.3 -- The Practical Dual-Track Strategy

**Track 1 (production):** Classical solvers as default. Quantum-inspired for large dense QUBO. Stride for routing/scheduling via structured variables. LNS as quantum integration scaffold (Principle 8) [11, 21].

**Track 2 (readiness):** Monitor D-Wave Advantage2, PASQAL neutral atoms. Track gate-based fault tolerance roadmaps (IBM 2029, Quantinuum 2030). Invest in structured-variable formulation expertise [6, 7, 8].

---

## 10. Maturity Timeline

**Production-ready today (2025-2026).** Quantum-inspired for dense QUBO. Stride for routing/scheduling. Classical solvers for all constrained problems. ~12 worldwide production deployments [5, 6, 21, 22, 35].

**Emerging (2027-2030).** Quantum advantage beyond crafted benchmarks. Fault-tolerant systems (200 logical qubits). PUBO decomposition. McKinsey projects $28B-$72B market by 2035; BCG projects $450B-$850B value by 2040 [49, 50, 51, 52].

**Long-term (2030+).** Thousands of error-corrected qubits. Quantum advantage on general constrained optimisation. The autonomous cross-paradigm meta-solver [15, 31, 49].

---

## 11. Reference List

[1] Larocca, M. et al. "Barren plateaus in variational quantum computing." Nature Reviews Physics, 2025. https://arxiv.org/abs/2405.00781

[2] Mao, R. et al. "QAOA-MaxCut has barren plateaus for almost all graphs." arXiv:2512.24577, 2026. https://arxiv.org/abs/2512.24577

[3] Bennett, C. H. et al. "Strengths and weaknesses of quantum computing." SIAM J. Computing, 26(5), 1510-1523, 1997. https://epubs.siam.org/doi/10.1137/S0097539796300933

[4] Krupke, D. "The CP-SAT Primer." 2024. https://d-krupke.github.io/cpsat-primer

[5] Aramon, M. et al. "Physics-inspired optimization for quadratic unconstrained problems using a Digital Annealer." Frontiers in Physics, 7, 48, 2019. https://www.frontiersin.org/articles/10.3389/fphy.2019.00048/full

[6] D-Wave Press Release. "D-Wave Introduces New Hybrid Quantum Solver at Qubits 2024." September 2024. https://www.dwavequantum.com/company/newsroom/press-release/

[7] D-Wave Documentation. "Leap Service's Hybrid Solvers." https://docs.dwavequantum.com/en/latest/industrial_optimization/leap_hybrid.html

[8] Hexaly. Product documentation, 2024-2026. https://www.hexaly.com

[9] Lucas, A. "Ising formulations of many NP problems." Frontiers in Physics, 2, article 5, 2014. https://www.frontiersin.org/articles/10.3389/fphy.2014.00005/full

[10] Kadowaki, T. & Nishimori, H. "Quantum annealing in the transverse Ising model." Physical Review E, 58, 5355, 1998. https://journals.aps.org/pre/abstract/10.1103/PhysRevE.58.5355

[11] Pisinger, D. & Ropke, S. "Large Neighborhood Search." In: Handbook of Metaheuristics, Springer, 2010. https://link.springer.com/chapter/10.1007/978-1-4419-1665-5_13

[12] Wolsey, L. A. et al. "Last fifty years of integer linear programming." European Journal of Operational Research, 2024. https://www.sciencedirect.com/science/article/pii/S0377221724008877

[13] Bixby, R. E. "A brief history of linear and mixed-integer programming computation." Documenta Mathematica, 2012. https://www.math.uni-bielefeld.de/documenta/vol-ismp/25_bixby-robert.pdf

[14] Grossmann, E. et al. "A Comprehensive Survey of Data Reduction Rules for the Maximum Weighted Independent Set Problem." arXiv:2412.09177, 2024. https://arxiv.org/abs/2412.09177

[15] Quinton, F. A. et al. "Quantum annealing applications, challenges and limitations." Scientific Reports, 15, 96220, 2025. https://www.nature.com/articles/s41598-025-96220-2

[16] Gamarnik, D. "The Overlap Gap Property." PNAS, 118(41), 2021. https://arxiv.org/abs/2108.06049

[17] Farhi, E. et al. "A Quantum Approximate Optimization Algorithm." arXiv:1411.4028, 2014. https://arxiv.org/abs/1411.4028

[18] Boros, E. et al. "Preprocessing of unconstrained quadratic binary optimization." RUTCOR RRR 10-2006, 2006/2008. https://users.cecs.anu.edu.au/~pcarr/qpbo/BorosRRR102006.pdf

[19] Kolmogorov, V. "QPBO." 2014. https://github.com/opengm/QPBO

[20] Munoz-Bauza, H. & Lidar, D. A. "Scaling advantage in approximate optimization with quantum annealing." PRL, 134(16), 160601, 2025. https://arxiv.org/abs/2401.07184

[21] Mohseni, M. et al. "Ising machines as hardware solvers of combinatorial optimization problems." Nature Reviews Physics, 4, 363-381, 2022. https://www.nature.com/articles/s42254-022-00440-8

[22] Goto, H. et al. "Combinatorial optimization by simulating adiabatic bifurcations." Science Advances, 5(4), eaav2372, 2019. https://www.science.org/doi/10.1126/sciadv.aav2372

[23] Toshiba. "SQBM+ Version 2 supports 10 million variables." November 2023. https://www.global.toshiba/ww/products-solutions/ai/sqbm.html

[24] McGeoch, C. C. & Bernstein, E. "Milestones on the Quantum Utility Highway." ACM Trans. Quantum Computing, 5(2), 2023. https://dl.acm.org/doi/10.1145/3674150

[25] Krol, A. et al. "Transport robot scheduling on quantum-hybrid and quantum-inspired hardware." Scientific Reports, 13, 18310, 2023. https://www.nature.com/articles/s41598-023-45368-2

[26] Ronnow, T. F. et al. "Defining and detecting quantum speedup." Science, 345(6195), 420-424, 2014. https://www.science.org/doi/10.1126/science.1252319

[27] Oshiyama, H. & Ohzeki, M. "Benchmark of quantum-inspired heuristic solvers for QUBO." Scientific Reports, 12, 2146, 2022. https://www.nature.com/articles/s41598-022-06070-5

[28] Kim, S. et al. "Distributed QAOA." arXiv:2407.20212, 2024/2025. https://arxiv.org/abs/2407.20212

[29] arXiv:2512.18464. "Hierarchical divide and conquer quantum approach." December 2025. https://arxiv.org/abs/2512.18464

[30] NASA QuAIL. "A Multilevel Approach for Solving Large-Scale QUBO Problems." arXiv:2408.07793, 2024. https://arxiv.org/abs/2408.07793

[31] Kerschke, P. et al. "Automated Algorithm Selection: Survey and Perspectives." Evolutionary Computation, 27(1), 2019. https://direct.mit.edu/evco/article/27/1/3/1083/Automated-Algorithm-Selection-Survey-and

[32] ProvideQ Toolbox. arXiv:2507.07649, July 2025. https://arxiv.org/abs/2507.07649

[33] Geissler, F. et al. "Quantum Portfolio Optimization: An Extensive Benchmark." arXiv:2509.17876, 2025. https://arxiv.org/abs/2509.17876

[34] Chandarana, P. et al. "The Quest for Quantum Advantage in Combinatorial Optimization." arXiv:2603.13607, 2026. https://arxiv.org/abs/2603.13607

[35] D-Wave. "In Production: Ford Otosan." SEC Filing, March 2025. https://www.dwavequantum.com/company/newsroom/press-release/

[36] Quantum Computing Report. "Quantum Lessons at the Port of Los Angeles." 2023. https://quantumcomputingreport.com/quantum-lessons-learned-at-the-port-of-los-angeles/

[37] Quantinuum. "Quantum Origin NIST Validation." April 2025. https://www.quantinuum.com/news/quantum-origin-nist-validation

[38] Wang, Z. et al. "XY mixers." Physical Review A, 101(1), 012320, 2020. https://journals.aps.org/pra/abstract/10.1103/PhysRevA.101.012320

[39] Hadfield, S. et al. "Quantum Alternating Operator Ansatz." Algorithms, 12(2), 34, 2019. https://www.mdpi.com/1999-4893/12/2/34

[40] Hess, M. et al. "Efficient QAOA Architecture for Multi-Constrained Optimization." arXiv:2506.03115, 2025. https://arxiv.org/abs/2506.03115

[41] arXiv:2502.14369. "Feedback-Based Quantum Strategies for Constrained Optimisation." 2025. https://arxiv.org/abs/2502.14369

[42] Xiang, D. et al. "Choco-Q." IEEE HPCA 2025. https://ieeexplore.ieee.org/document/HPCA2025

[43] Gilliam, A. et al. "Grover adaptive search for constrained polynomial binary optimization." Quantum, 5, 428, 2021. https://quantum-journal.org/papers/q-2021-04-08-428/

[44] Sano, Y. et al. "Accelerating Grover Adaptive Search." IEEE Trans. QE, 5, 2024. https://ieeexplore.ieee.org/document/10506799

[45] Prog-QAOA. Quantum, 9, 1663, 2025. https://quantum-journal.org/papers/q-2025-03-20-1663/

[46] Grossmann, E. et al. "Accelerating Reductions Using GNNs for MWIS." ACDA25, SIAM, 2025. https://doi.org/10.1137/1.9781611978759.12

[47] Quantagonia. Product documentation. https://www.quantagonia.com/blog

[48] Medvidovic, M. & Cirac, J. I. "Classical variational simulation of QAOA." npj QI, 7, 101, 2021. https://www.nature.com/articles/s41534-021-00440-z

[49] IBM Quantum. "Scaling for quantum advantage and beyond." 2025. https://www.ibm.com/quantum/blog

[50] McKinsey. "The Year of Quantum." 2025. https://www.mckinsey.com/capabilities/mckinsey-digital/our-insights/quantum-technology-monitor

[51] BCG. "Quantum Computing Value Creation." 2024. https://www.bcg.com/publications/2024/quantum-computing-value-creation

[52] Gartner. "Top 10 Strategic Technology Trends for 2025." 2024. https://www.gartner.com/en/articles/gartner-top-10-strategic-technology-trends-for-2025

---

*End of Global Summary -- Quantum & Classical Combinatorial Optimization*
*Synthesising 8 Part reports covering 61 questions, anchored on 8 cross-cutting principles.*
*For depth on any topic, refer to the corresponding Part report as indicated throughout.*