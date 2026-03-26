# Part 9 — Content, Positioning & Communication Strategy

**Quantum & Classical Combinatorial Optimization — Integrated Report Series**

**Author:** Mark Thienpont
**Date:** March 2026
**Scope:** How to communicate the quantum optimisation story credibly for consulting and publication — covering positioning for technical business audiences, use case assessment models, the "abandoned problem" opportunity pattern, content series structure, and the three uplift mechanisms.

---

## Table of Contents

1. Executive Summary
2. Terminology List
3. Main Text
   - 9.1 — Positioning Quantum Optimization for a Technical Business Audience
   - 9.2 — The Five-Dimensional Use Case Assessment Model
   - 9.3 — The "Abandoned Problem" Pattern
   - 9.4 — Content Series Structure: From Problem Identification to Actionable Strategy
   - 9.5 — Three Mechanisms of Quantum/Quantum-Inspired Uplift on Structured Variables
4. Reference List

---

## Executive Summary

This report addresses the communication challenge: how to position quantum optimisation credibly for a technical business audience without falling into either the hype trap ("quantum will solve everything") or the dismissal trap ("quantum doesn't work"). Five questions are addressed, culminating in a practical content strategy for consulting and publication.

The positioning challenge is fundamentally about honesty with nuance [1, 2, 3]. Quantum-inspired hardware works today for specific problem classes; true quantum advantage for general optimisation remains undemonstrated; and the gap between investment and deployment is closing but slowly [1, 2, 3]. The credible narrative acknowledges all three simultaneously: "Optimisation is where quantum-adjacent technology creates value today. Not quantum computing in the general sense — but quantum-inspired hardware and hybrid quantum-classical architectures, applied to dense combinatorial problems that classical solvers handle poorly."

A five-dimensional use case assessment model replaces the simplistic "is it NP-hard?" screening: combinatorial nature, sufficient scale, dense coupling, recurrence, and business value sensitivity [1, 4]. Density alone is necessary but not sufficient — the problem must also be large enough to exceed classical exact solver capacity, recur frequently enough to justify integration investment, and generate business value sensitive to solution quality [4, 5].

The "abandoned problem" pattern — problems that organisations stopped trying to optimise because classical solvers couldn't handle them at full scale — represents the highest-value opportunity for quantum-inspired technology [1, 5]. These problems have been relegated to manual heuristics, rule-of-thumb scheduling, or simplified models, and organisations have forgotten they could be solved better. Systematic identification requires examining where organisations use simplified rules despite having rich data, where planning teams rely on experience rather than computation, and where "good enough" solutions are accepted without measurement of the gap to optimal [5].

The three uplift mechanisms — quantum tunnelling through permutation barriers, massively parallel structured-space sampling, and nonlinear/surrogate-model objectives — have different evidence strengths, and honest communication requires distinguishing between them [1, 6, 7, 8].

---

## Terminology List

| Term | Definition |
|------|-----------|
| **Abandoned problem** | An optimisation problem that an organisation stopped trying to solve computationally due to scale or complexity, relying instead on manual heuristics or rules of thumb [5]. |
| **Dense coupling** | A problem structure where most variables interact with most other variables, producing a Q-matrix with high fill ratio — the regime where quantum-inspired hardware excels [1, 4]. |
| **Five-dimensional model** | The author's framework for assessing quantum-inspired use case suitability: combinatorial nature, sufficient scale, dense coupling, recurrence, business value sensitivity [4]. |
| **Permutation barrier** | An energy barrier in the optimisation landscape separating good solutions in permutation space, surmountable by quantum tunnelling but trapping classical local search [6, 7]. |
| **Structured variable** | List, set, or disjoint-list variable types carrying implicit combinatorial constraints; the key encoding innovation for quantum-inspired advantage [1, 8]. |
| **Uplift mechanism** | A specific physical or computational mechanism through which quantum or quantum-inspired technology improves solution quality or speed relative to classical approaches [6, 7, 8]. |

---

## Main Text

### 9.1 — Positioning Quantum Optimization for a Technical Business Audience

The positioning challenge requires navigating between two failure modes: overselling (which destroys credibility when promises are unmet) and underselling (which misses genuine near-term opportunity in quantum-inspired technology) [1, 2, 3].

**The credible narrative structure.** The recommended positioning follows a three-part structure:

*Part A — The optimisation opportunity.* Start with the business problem, not the technology. "Your organisation faces combinatorial optimisation problems — scheduling, routing, sequencing, resource allocation — that grow exponentially harder with scale. Many of these problems have been simplified or abandoned because existing tools couldn't handle them at full complexity." This establishes relevance without mentioning quantum.

*Part B — The technology landscape, honestly.* "Three technology categories address these problems: classical solvers (Gurobi, CPLEX), which remain the gold standard for constrained problems up to moderate scale; quantum-inspired hardware (Fujitsu Digital Annealer, Toshiba SQBM+), which excels on dense, large-scale combinatorial problems today; and quantum computing (D-Wave, gate-based), which shows early promise but has not yet demonstrated practical advantage over the best classical methods for real-world optimisation." This positions quantum-inspired as the actionable near-term option (Cross-cutting principle 4).

*Part C — The strategic posture.* "Design your optimisation pipeline classically, using the best formulation and solver for each problem. Build the interface layer so quantum-inspired or quantum sub-solvers can substitute at the QUBO or structured-variable level when they demonstrably improve outcomes. Monitor the quantum roadmap, but don't bet production workflows on unproven quantum advantage." (Cross-cutting principle 8.)

**What to avoid.** Never claim quantum speedup without specifying speedup type (per-instance, constant, or scaling), baseline (SA, best classical, or Gurobi), and problem class [9]. Never imply gate-based QAOA is a near-term production option — it is not, and the theoretical barriers (barren plateaus, OGP, noise) are fundamental, not merely engineering challenges [10, 11]. Never describe QUBO as "the universal optimisation format" without noting the structural information it destroys [12].

**What to emphasise.** The real story is that optimisation — not quantum — is the transformative technology. Quantum-inspired hardware is one tool in the optimisation toolkit, valuable for specific problem structures and scales. The organisations achieving production value (Ford Otosan, Toyota, NTT DOCOMO) chose well-defined combinatorial problems and hybrid architectures — they did not deploy bare quantum hardware [1, 2, 3].

### 9.2 — The Five-Dimensional Use Case Assessment Model

The common screening question "is the problem NP-hard?" is necessary but radically insufficient for identifying genuine quantum-inspired use cases [4, 5]. All interesting combinatorial problems are NP-hard; the question is whether quantum-inspired technology outperforms classical alternatives on the specific instance at hand.

**The five dimensions:**

*Dimension 1 — Combinatorial nature.* The problem must involve discrete decisions with combinatorial explosion: binary assignments, permutations, subset selections, or sequencing. Continuous optimisation, simulation, and machine learning are not current quantum-inspired targets [4].

*Dimension 2 — Sufficient scale.* The problem must be large enough that classical exact solvers (Gurobi, CPLEX) cannot solve it to optimality within practical time limits. If Gurobi handles it in seconds, there is no opportunity for quantum-inspired improvement. The threshold depends on problem structure: ~200 dense variables, ~3,000 sparse variables, or ~100,000 variables with tight LP relaxation [4, 13].

*Dimension 3 — Dense coupling.* The interaction structure must be dense enough that quantum-inspired hardware operates in its native regime. Sparse problems (few interactions per variable) are the wrong regime for Ising machines — this is the single most important screening criterion and the one most often missed (Cross-cutting principle 1) [1, 4, 14]. The Markowitz portfolio model (dense covariance coupling) is the reference positive example; vehicle routing on a sparse road network is the reference negative example (Cross-cutting principle 6).

*Dimension 4 — Recurrence.* The problem must recur frequently enough to justify the investment in quantum-inspired solver integration. A one-off planning problem is better served by consulting a classical OR expert. Daily scheduling, hourly dispatching, or continuous real-time optimisation (like the Port of Los Angeles) justifies the integration overhead [4, 5].

*Dimension 5 — Business value sensitivity.* The business value must be sensitive to solution quality — specifically, the gap between the current heuristic solution and a better one must translate to measurable financial, operational, or strategic benefit. Problems where "any feasible solution is equally good" offer no uplift potential [4, 5].

**Applying the model.** Score each dimension as pass/fail or low/medium/high. A strong use case passes all five dimensions with at least "medium" scores. The most common failure modes are: (a) the problem is NP-hard but sparse (fails Dimension 3), (b) the problem is dense but small enough for Gurobi (fails Dimension 2), and (c) the problem is large and dense but occurs once per year (fails Dimension 4).

### 9.3 — The "Abandoned Problem" Pattern

The highest-value opportunity for quantum-inspired technology is not competing with existing solvers on well-served problems — it is reopening problems that organisations stopped trying to solve [5].

**The pattern.** An organisation once attempted to optimise a complex operational process: production sequencing across multiple lines and constraints, workforce scheduling with hundreds of rules, or supply chain coordination across dozens of nodes. Classical solvers at the time (or available OR expertise) couldn't handle the full problem at scale. The organisation adopted a simplification: a rule of thumb, a manual process, a greedy heuristic, or a decomposition into independent subproblems that ignores cross-subproblem interactions. Over time, the organisation forgot that a better solution was theoretically possible — the simplified approach became "how we do it," and the full optimisation problem was abandoned [5].

**Why quantum-inspired technology reopens these problems.** The key insight is that many abandoned problems are dense combinatorial problems — exactly the regime where quantum-inspired hardware excels. The n²-variable explosion that made MILP formulation impractical can be bypassed with structured variables (list, set, disjoint-list). The dense coupling that prevented decomposition is handled natively by Fujitsu DA or Toshiba SQBM+. The problem didn't become easier — the available tools became better matched to its structure [1, 5, 8].

**Systematic identification.** To find abandoned problems in a client organisation:

*Signal 1: Manual planning despite rich data.* "We have all the data in SAP, but the planner uses Excel and experience." This indicates the full optimisation was never automated — or was automated but abandoned.

*Signal 2: Fixed rules where flexibility would add value.* "Vehicles always follow the same routes," "machines are always assigned to the same product families," "shifts follow a fixed 4-week pattern." These fixed rules represent frozen solutions to abandoned optimisation problems.

*Signal 3: Independent optimisation of coupled systems.* "The production schedule is set first, then logistics plans around it." Decoupling decisions that should be jointly optimised indicates the full problem was too large for available tools.

*Signal 4: "Good enough" without measurement.* "Our current scheduling works fine" — but the gap to optimal has never been quantified. A 5% improvement on a $100M logistics operation is $5M annually.

### 9.4 — Content Series Structure: From Problem Identification to Actionable Strategy

For a content series targeting a technical business audience (Medium, LinkedIn, conference presentations), the following structure moves from problem to solution without premature technology focus [1, 5].

**Article 1: "The Optimisation Gap — Why Most Organisations Leave Money on the Table."** Focus on the business problem. Quantify the gap between current heuristic solutions and theoretical optima using public case study data (Ford Otosan's 83% scheduling improvement, NTT DOCOMO's 27-hour to 40-second reduction). No technology discussion — pure business value framing.

**Article 2: "The Solver Landscape — A Practitioner's Guide to What Actually Works."** Honest comparison of classical, quantum-inspired, and quantum solvers. The five-tier hierarchy from Part 4. The message: "The choice is not classical vs quantum — it's matching the right tool to the right problem." Include the five-dimensional use case model.

**Article 3: "The Abandoned Problem — Your Biggest Optimisation Opportunity Sits in Plain Sight."** The abandoned problem pattern with industry-specific examples. How to identify them. The message: "The problems you stopped trying to solve are often the highest-value targets for new optimisation technology."

**Article 4: "From Pilot to Production — What the Twelve Quantum Success Stories Have in Common."** Analysis of confirmed production deployments. Common traits of successful adopters. The Japan phenomenon. The honest assessment of quantum vs classical contribution to business value.

**Article 5: "Design Classically, Prepare for Quantum — A Practical Strategy."** The dual-track strategy. How to build optimisation pipelines with quantum-inspired sub-solver insertion points. The LNS/fix-and-optimise pattern as quantum integration scaffold. ROI framework for quantum-inspired investment.

### 9.5 — Three Mechanisms of Quantum/Quantum-Inspired Uplift on Structured Variables

Three distinct mechanisms explain how quantum and quantum-inspired technology can improve outcomes on structured-variable formulations, each with different evidence strength [6, 7, 8].

**Mechanism 1: Quantum tunnelling through permutation barriers.** In list-variable search, the energy landscape over permutation space exhibits tall, thin barriers separating good basins of attraction. Quantum annealing can tunnel through these barriers directly, accessing solutions that classical local search (which must climb over barriers) cannot reach efficiently [6, 7]. *Evidence strength: Moderate.* The theoretical foundation is well-established (adiabatic theorem, tunnelling through thin barriers) [6]. D-Wave's March 2025 demonstration showed tunnelling on permutation-like structures [7]. Munoz-Bauza and Lidar (2025) demonstrated scaling advantage on 2D spin glasses with QAC [15]. However, the generalisability to arbitrary combinatorial landscapes is unproven, and classical counterattacks (Mauron and Carleo; Tindall et al.) have matched or surpassed D-Wave on specific instances [16, 17].

**Mechanism 2: Massively parallel structured-space sampling.** Quantum-inspired platforms (SQBM+, Fujitsu DA, Fixstars) implement highly parallelised search using GPUs or custom ASICs. When combinatorial structure is encoded via set/list variables and translated to efficient QUBO subproblems, the hardware evaluates millions of candidate permutation moves per second [8, 14]. *Evidence strength: Strong.* The hardware parallelism is a physical fact, not a theoretical claim. Benchmark evidence consistently shows quantum-inspired hardware outperforming single-core and multi-core classical heuristics on dense problems [14, 18, 19]. The advantage is architectural (ASIC/GPU vs CPU) rather than quantum-mechanical.

**Mechanism 3: Nonlinear and surrogate-model objectives.** D-Wave Stride accepts arbitrary nonlinear objectives over list/set variables — products of 3+ variables, min/max, logical OR — without linearisation [8]. Since January 2026, ML surrogate models can be embedded directly in the objective [8]. No MILP solver can handle nonlinear objectives natively without linearisation or MINLP reformulation. *Evidence strength: Early.* D-Wave's quadratic assignment benchmark shows Stride finding feasible solutions where other solvers fail on large instances (N=150, N=256) [8]. However, the number of published independent benchmarks is small, and the nonlinear capability has not been systematically compared against MINLP solvers (BARON, Octeract) or metaheuristics on standard nonlinear benchmarks [8].

**Communication guidance.** When presenting uplift mechanisms to a technical business audience: lead with Mechanism 2 (strongest evidence, easiest to explain — "specialised hardware for a specific computation pattern"), mention Mechanism 1 as the theoretical quantum foundation (but acknowledge the ongoing debate), and present Mechanism 3 as a promising capability that is still being validated. Never claim "quantum advantage" without specifying which mechanism and against which baseline.

---

## Reference List

[1] Quinton, F. A. et al. "Quantum annealing applications, challenges and limitations for optimisation problems compared to classical solvers." Scientific Reports, 15, 96220, 2025. https://www.nature.com/articles/s41598-025-96220-2

[2] Quantum Computing Report. "Recap: D-Wave Qubits 2025 Conference." April 2025. https://quantumcomputingreport.com/recap-d-wave-qubits-2025-conference/

[3] D-Wave Quantum. "D-Wave Reports First Quarter 2025 Results." SEC Filing, 2025. https://ir.dwavequantum.com/

[4] Mohseni, M. et al. "Ising machines as hardware solvers of combinatorial optimization problems." Nature Reviews Physics, 4, 363–381, 2022. https://www.nature.com/articles/s42254-022-00440-8

[5] D-Wave Quantum. "In Production: Ford Otosan Deploys Vehicle Manufacturing Application Built with D-Wave Technology." BusinessWire / SEC Filing, March 2025. https://www.dwavequantum.com/company/newsroom/press-release/

[6] Albash, T. & Lidar, D. A. "Adiabatic quantum computation." Reviews of Modern Physics, 90, 015002, 2018. https://journals.aps.org/rmp/abstract/10.1103/RevModPhys.90.015002

[7] King, A. D. et al. "Beyond-classical computation in quantum simulation." Science, 388, 199–204, 2025. https://www.science.org/doi/10.1126/science.ado6285

[8] D-Wave Documentation. "Leap Service's Hybrid Solvers." https://docs.dwavequantum.com/en/latest/industrial_optimization/leap_hybrid.html

[9] Rønnow, T. F. et al. "Defining and detecting quantum speedup." Science, 345(6195), 420–424, 2014. https://www.science.org/doi/10.1126/science.1252319

[10] Larocca, M. et al. "Barren plateaus in variational quantum computing." Nature Reviews Physics, 2025. https://arxiv.org/abs/2405.00781

[11] Gamarnik, D. "The Overlap Gap Property: A Topological Barrier to Optimizing over Random Structures." PNAS, 118(41), 2021. https://arxiv.org/abs/2108.06049

[12] Lucas, A. "Ising formulations of many NP problems." Frontiers in Physics, 2, article 5, 2014. https://www.frontiersin.org/articles/10.3389/fphy.2014.00005/full

[13] Wolsey, L. A. et al. "Last fifty years of integer linear programming." European Journal of Operational Research, 2024. https://www.sciencedirect.com/science/article/pii/S0377221724008877

[14] Aramon, M. et al. "Physics-inspired optimization for quadratic unconstrained problems using a Digital Annealer." Frontiers in Physics, 7, 48, 2019. https://www.frontiersin.org/articles/10.3389/fphy.2019.00048/full

[15] Munoz-Bauza, H. & Lidar, D. A. "Scaling advantage in approximate optimization with quantum annealing." Physical Review Letters, 134(16), 160601, 2025. https://arxiv.org/abs/2401.07184

[16] Mauron, L. & Carleo, G. "Time-dependent variational Monte Carlo simulation of quantum annealing in spin glass models." arXiv:2503.08247, 2025. https://arxiv.org/abs/2503.08247

[17] Tindall, J. et al. "Classical approach demonstrably outperforms quantum annealing on spin glass problems." arXiv:2503.05693, 2025. https://arxiv.org/abs/2503.05693

[18] Oshiyama, H. & Ohzeki, M. "Benchmark of quantum-inspired heuristic solvers for QUBO." Scientific Reports, 12, 2146, 2022. https://www.nature.com/articles/s41598-022-06070-5

[19] Goto, H. et al. "Combinatorial optimization by simulating adiabatic bifurcations in nonlinear Hamiltonian systems." Science Advances, 5(4), eaav2372, 2019. https://www.science.org/doi/10.1126/sciadv.aav2372

---

*End of Part 9 — Content, Positioning & Communication Strategy*
*Total scope: 5 questions answered (9.1–9.5), covering how to communicate the quantum optimisation story credibly for consulting and publication.*