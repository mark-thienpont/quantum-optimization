# Part 4 — The Solver Landscape

**Quantum & Classical Combinatorial Optimization — Integrated Report Series**

**Author:** Mark Thienpont
**Date:** March 2026
**Scope:** Which technologies exist for solving combinatorial optimization problems, what can each do, and how to choose between them — covering classical solvers, quantum-inspired hardware, quantum hardware, multi-paradigm commercial solvers, and the auto-orchestration frontier.

---

## Table of Contents

1. Executive Summary
2. Terminology List
3. Main Text
   - 4A — Classical Solvers
     - 4A.1 — Commercial vs Open-Source ILP Solvers
     - 4A.2 — What Gurobi/CPLEX Can Solve and Where Their Limits Are
   - 4B — Quantum-Inspired Hardware
     - 4B.1 — The Full Landscape of Quantum-Inspired Solvers
     - 4B.2 — Per-Platform Capabilities, Benchmarks, and Evidence Strength
     - 4B.3 — Where Quantum-Inspired Outperforms and Underperforms Classical
   - 4C — Quantum Hardware
     - 4C.1 — D-Wave Quantum Annealing: Trajectory from 2014 to 2025
     - 4C.2 — Largest QAOA Demonstrations on Real Hardware
     - 4C.3 — PASQAL's Neutral-Atom Architecture for Combinatorial Problems
   - 4D — Multi-Paradigm Commercial Solvers
     - 4D.1 — D-Wave Stride vs Hexaly vs Quantagonia
     - 4D.2 — Stride's DAG-Based Model: Purpose, Structural Visibility, and QPU Contribution
     - 4D.3 — External Solver Pluggability and Local Execution
     - 4D.4 — Open-Source and Academic Equivalents
   - 4E — Auto-Orchestration Frontier
     - 4E.1 — Distance to Automatic Paradigm/Decomposition/Solver Selection
4. Reference List

---

## Executive Summary

This report surveys the complete solver landscape for combinatorial optimization as of early 2026, covering 14 questions across five technology categories. The analysis integrates peer-reviewed benchmarks, vendor documentation, and independent evaluations to produce an honest, practitioner-oriented assessment.

The landscape exhibits a clear five-tier hierarchy [1, 2, 3]. Classical exact solvers (Gurobi, CPLEX) dominate constrained problems at moderate scale with provable optimality guarantees [1, 4, 5]. Quantum-inspired hardware (Fujitsu Digital Annealer, Toshiba SQBM+) delivers the strongest performance for large-scale dense combinatorial optimization, handling 8,000 to 10 million variables with full connectivity [1, 6, 7, 8]. D-Wave quantum annealing (hybrid) is competitive for QUBO/Ising problems, with the 2025 scaling advantage result providing the first evidence of genuine quantum benefit in approximate optimization [9, 10]. Classical heuristics (SA, PT-ICM) remain the universal baseline — free, well-understood, and scaling to millions of variables [1, 11]. Gate-based quantum optimization (QAOA, VQE) is currently the weakest approach for practical combinatorial optimization, limited to ~56–156 variables with solution quality that does not surpass classical algorithms, but it is the only approach with a clear path to fault tolerance and algorithmic universality [1, 12, 13, 14].

The emerging category of multi-paradigm commercial solvers — D-Wave's Stride, Hexaly, and Quantagonia's HybridSolver — represents a new frontier where quantum, quantum-inspired, and classical paradigms are combined under unified interfaces [15, 16, 17]. Stride's DAG-based model provides structural visibility that flat QUBO/BQM lacks, supporting list, set, and disjoint-list variable types [15, 18]. Hexaly claims fully automatic cross-paradigm selection across classical paradigms with over 400 enterprise customers [16]. Quantagonia accepts standard MIP formats and provides the most accessible quantum integration path for OR practitioners [17].

Fully automatic cross-paradigm orchestration — a meta-solver that analyses an arbitrary problem and selects the best paradigm — remains an estimated 10+ years away, blocked by three structural barriers: the reformulation wall, the feature generalisation ceiling, and the absence of cross-paradigm benchmarks [19, 20, 21]. The ProvideQ toolbox (KIT, Germany) is the most conceptually aligned academic project with this vision [22, 23].

The most important practical takeaway is that solver choice should be driven by problem structure, scale, and time horizon — not by the word "quantum" (Cross-cutting principle 4 and 8).

---

## Terminology List

| Term | Definition |
|------|-----------|
| **Advantage2** | D-Wave's latest quantum annealing processor, generally available since May 2025, with ~4,400 qubits on a Zephyr topology (20-way connectivity), 40% increased energy scale, 75% reduced noise, and 2× coherence time vs. Advantage [9, 10]. |
| **bSB / dSB** | Ballistic and Discrete variants of Simulated Bifurcation; dSB discretises spin variables for improved scaling to millions of variables [7, 8]. |
| **Chimera graph** | The qubit connectivity topology of older D-Wave processors (up to 2000Q); structured sparse graph with 8-qubit unit cells [1]. |
| **CP-SAT** | Google's hybrid solver combining CP, SAT-style CDCL, and LP relaxation; gold medallist at MiniZinc Challenge 2018–2025 [24, 25]. |
| **DAG (Directed Acyclic Graph)** | In Stride, the computational graph where every variable, constant, and operation is a node with directed edges encoding data flow [15, 18]. |
| **Digital Annealer (DA)** | Fujitsu's CMOS-based, room-temperature ASIC implementing rejection-free SA with parallel trial; four generations from 1,024 to 100,000+ variables [6, 26]. |
| **Embedding** | Mapping logical problem variables onto chains of physical qubits to achieve required connectivity on sparse quantum hardware topologies [1, 27]. |
| **GW algorithm** | The Goemans-Williamson 0.878-approximation for MaxCut via SDP; the standard classical benchmark for QAOA comparisons [1, 12]. |
| **Hexaly** | Commercial multi-paradigm solver (formerly LocalSolver, rebranded November 2023) offering automatic cross-paradigm selection; 400+ enterprise customers [16]. |
| **HiGHS** | The leading open-source LP/MILP solver; competitive with commercial solvers on LP but 2–10× slower on MILP [4, 28]. |
| **Hybrid solver** | A system combining quantum and classical resources; D-Wave's hybrid solver uses proprietary decomposition to handle up to 2M variables [1, 15]. |
| **Ising machine** | Any hardware that solves Ising-model/QUBO problems directly through physical dynamics, including quantum annealers, digital annealers, and optical/photonic approaches [11]. |
| **Leap** | D-Wave's cloud platform providing access to QPU, hybrid solvers, and Ocean SDK [15, 18]. |
| **Minor embedding** | See Embedding. For fully connected N-variable QUBO on Pegasus topology, requires O(N²) physical qubits, limiting effective size to ~177 fully connected variables [1, 27]. |
| **MQLib** | A library of MaxCut and QUBO benchmark instances; used for large-scale solver evaluation [1]. |
| **NISQ** | Noisy Intermediate-Scale Quantum; the current era of quantum devices with 50–1,000+ qubits without fault tolerance [1, 12, 13]. |
| **Ocean SDK** | D-Wave's open-source Python SDK (47 repositories, Apache 2.0) for problem formulation, embedding, and hybrid workflows [15]. |
| **Pegasus graph** | D-Wave Advantage qubit topology with 15-way connectivity per qubit [1, 9]. |
| **PT-ICM** | Parallel Tempering with Isoenergetic Cluster Moves; the state-of-the-art classical heuristic and yardstick for D-Wave speedup claims [1, 9]. |
| **QAC** | Quantum Annealing Correction; error-suppressing code creating ~1,300 logical qubits on Advantage [9, 10]. |
| **Quantagonia** | German startup providing HybridSolver accepting standard LP/MIP formats with quantum module integration [17]. |
| **SCIP** | The fastest non-commercial MIP solver; the basis for GCG's automatic decomposition detection [4, 29]. |
| **SQBM+** | Toshiba's Simulated Quantum Bifurcation Machine Plus; scales to 10 million variables on GPUs/FPGAs [7, 8, 30]. |
| **Stride** | D-Wave's nonlinear-program hybrid solver supporting list, set, and disjoint-list variables via DAG-based formulation [15, 18]. |
| **TESB** | Tabu-Enhanced Simulated Bifurcation (2026); achieves up to 1,000× TTS reduction over standard SB [31]. |
| **TTS (Time-to-Solution)** | Wall-clock time to find the ground state with target probability (typically 99%); TTS₉₉ is the standard metric [1, 32]. |
| **TTε (Time-to-Epsilon)** | Time to find a solution within ε of the ground state energy; enabled the first demonstration of quantum scaling advantage [9, 10]. |
| **Zephyr graph** | D-Wave Advantage2 qubit topology with 20-way connectivity per qubit [9, 10]. |

---

## Main Text

### 4A — Classical Solvers

#### 4A.1 — Commercial vs Open-Source ILP Solvers

The classical solver landscape for combinatorial optimisation divides into commercial leaders, open-source alternatives, and a hybrid category that blurs the boundary [4, 5, 24, 25, 28, 29].

**Commercial leaders.** Gurobi (founded 2008 by former CPLEX developers) and IBM CPLEX are the dominant commercial MILP solvers. Both offer provable optimality guarantees, sophisticated presolve, cutting planes, heuristics, and parallel branch-and-bound. FICO Xpress rounds out the top tier. Bixby (2012) documented the cumulative ~2,000,000× speed improvement in MILP solving since 1991, combining hardware and algorithmic gains [33]. The commercial solvers maintain a 2–10× speed advantage over the best open-source alternatives on MILP benchmarks, attributed to decades of proprietary presolve, cut generation, and heuristic engineering [4, 28].

**Open-source alternatives.** HiGHS (University of Edinburgh) is the leading open-source LP/MILP solver, competitive with commercial solvers on pure LP problems but typically 2–10× slower on MILP [4, 28]. SCIP (ZIB Berlin) is the fastest non-commercial solver for MILP and the only open-source framework supporting automatic decomposition detection via GCG [29]. Google's CP-SAT integrates CP propagation with SAT-style conflict-driven clause learning and LP relaxation — it has won gold at the MiniZinc Challenge from 2018 through 2025 across Fixed, Free, Parallel, and Local Search categories, making it the strongest open-source option for scheduling, assignment, and sequencing problems [24, 25]. Clarabel (Oxford) provides a competitive open-source interior-point solver for conic programs (LP, QP, SOCP, SDP).

**For MWIS specifically.** The MWIS problem — central to this research programme's railway rescheduling application — can be solved as a standard MILP (maximise weighted independent set subject to adjacency constraints) by Gurobi/CPLEX, or by specialised branch-and-reduce algorithms. The comprehensive survey by Großmann et al. (2024) documents the state of the art in exact and heuristic MWIS solvers, noting that reduction-based approaches (using the graph-level rules from Part 3) combined with branch-and-bound constitute the strongest current methodology for large sparse instances [34]. For dense instances, Gurobi/CPLEX with MILP formulation remains competitive up to approximately 3,000 variables.

#### 4A.2 — What Gurobi/CPLEX Can Solve and Where Their Limits Are

Gurobi and CPLEX should be the default first choice for any constrained combinatorial optimisation problem, because they provide the unique combination of provable optimality, native constraint handling, and mature ecosystem [4, 5].

**Tractable regime.** For MILP with tight LP relaxation (integrality gap < 5%), modern commercial solvers routinely handle 100,000+ binary variables. For moderate-density QP/MIQP, problems with up to ~1,000 variables with quadratic objectives are tractable. Network flow problems scale to millions of variables. Set covering and facility location problems with strong LP relaxations handle 10,000+ binary variables [4, 5, 33].

**Scaling limits.** The limits are problem-structure-dependent, not purely size-dependent. Weak LP relaxation is the primary limit: problems with integrality gaps exceeding 20% (vehicle routing, quadratic assignment, dense scheduling) hit computational walls at modest sizes (100–500 variables). Symmetry is the secondary limit: problems with many interchangeable entities (identical machines, identical vehicles) cause redundant branching even with tight relaxations. Dense QUBO is structurally unfavourable: Gurobi can handle QUBO via MIQP formulation, but the all-to-all coupling and absence of exploitable constraints limit scalability to roughly 200 fully connected variables [1, 4].

**Why they should be the default.** Gurobi was the only solver to complete the full Geißler et al. (2025) portfolio benchmark — 250 instances with up to 1,000 assets — solving all instances to proven optimality in seconds, while D-Wave hybrid and QAOA failed to match on most instances [35]. Quinton et al. (2025) found the D-Wave hybrid solver competitive with Gurobi only for binary quadratic problems with native Ising structure; for all constrained problems, Gurobi dominated [2]. The transport robot scheduling study by Krol et al. (2023) demonstrated Gurobi consistently outperforming both Fujitsu DA and D-Wave on the same problem formulated as both MILP and QUBO [36].

### 4B — Quantum-Inspired Hardware

#### 4B.1 — The Full Landscape of Quantum-Inspired Solvers

Eight distinct quantum-inspired platforms are active as of early 2026, each with different architectural foundations, variable limits, and maturity levels [1, 6, 7, 8, 11, 30, 37, 38].

**Fujitsu Digital Annealer (DA).** CMOS-based ASIC implementing rejection-free simulated annealing with parallel trial. Four generations: DA1 (2018, 1,024 fully connected variables, 16-bit), DA2 (2018, 8,192 fully connected, 64-bit with replica exchange), DA3 (2021, 100,000 variables via hybrid architecture), DA4 (2022, 100,000+ with GPU acceleration) [6, 26]. Full all-to-all connectivity within on-chip capacity. Solution time largely size-independent within hardware limits [6].

**Toshiba SQBM+.** Algorithm based on simulating adiabatic bifurcations in nonlinear Hamiltonian systems (Kerr-nonlinear parametric oscillators) [7, 8]. Runs on standard GPUs and FPGAs. SQBM+ v2 (November 2023) scales to 10 million variables [30]. The TESB enhancement (2026) incorporates tabu search for up to 1,000× TTS reduction [31]. Available on AWS Marketplace, Azure Marketplace, and Strangeworks [30].

**NEC Vector Annealing.** Vectorised simulated annealing on SX-Aurora TSUBASA vector supercomputer with 1.5 TB/s memory bandwidth. Version 2 (2022) supports 300,000 fully connected bits on 8 VE cards [37]. Claimed 30× speed improvement over v1. No peer-reviewed independent benchmark comparing NEC VA against other solvers was identified [1, 37].

**Hitachi CMOS Annealer.** Room-temperature CMOS implementation using stochastic bit-flip dynamics. Supports up to 2,048 fully connected binary variables (2020 specification). Academic focus; limited commercial deployment outside Japan [11].

**Fixstars Amplify.** GPU-accelerated platform providing unified API access to multiple Ising machine backends (D-Wave, Fujitsu DA, Toshiba SBM, Hitachi CMOS, and classical solvers). Acts as middleware rather than proprietary hardware. The Amplify SDK handles QUBO formulation, solver selection, and result interpretation [11].

**NTT CIM / LASOLV.** Coherent Ising Machine using optical parametric oscillators in a fibre-optic loop. Experimental demonstrations up to 100,000 spins. NTT's LASOLV (Large-Scale Optimization Solver) is the commercial variant, achieving up to 100,000 fully connected variables. Strong on dense, fully connected problems but limited by optical system stability [11, 38].

**VeloxQ.** Emerging platform using memristive crossbar arrays for analogue Ising computation. Early-stage; limited benchmark data available. Potential for extreme energy efficiency [11].

**p-bit computing.** Probabilistic computing using stochastic magnetic tunnel junctions (p-bits) that naturally fluctuate between 0 and 1. Purdue-Tohoku collaboration demonstrated up to 10 million updates per second on a compact chip. Strong theoretical foundations connecting to Boltzmann machines. Not yet commercially available but represents a promising hardware paradigm [11].

#### 4B.2 — Per-Platform Capabilities, Benchmarks, and Evidence Strength

The evidence base varies dramatically across platforms [1, 6, 7, 8].

**Fujitsu DA: Strong evidence.** Aramon et al. (2019, Frontiers in Physics) established the DA's profile: ~100× TTS speedup over single-core SA on fully connected SK spin glasses at 1,024 variables, but no speedup on sparse 2D problems [6]. Matsubara et al. (2020) reported DAv2 achieved best cuts on 62 of 65 G-set MaxCut instances [39]. Shaglel et al. (2025) found DAv2 yielded better cuts on ~69% of 2,125 graphs up to 53,000 variables [40]. Oshiyama and Ohzeki (2022, Scientific Reports) tested four solvers: DA ranked first on NAE 3-SAT at the phase transition point [41]. Jiang et al. (2024) found DAv3 consistently outperformed D-Wave Advantage QPU and a GPU annealer across eight problem types on 2,000-variable instances [42]. Şeker et al. (2024) showed DA outperformed Gurobi on routing problems, finding equivalent solutions in 2 minutes versus 2 hours [43]. Against the Lucas (2014) taxonomy of NP-hard problems: DA has demonstrated competitive or superior results on MaxCut, graph colouring, quadratic assignment, VRPTW, portfolio optimisation, and NAE-SAT.

**Toshiba SQBM+: Strong evidence.** Goto et al. (2019, Science Advances) demonstrated a single-FPGA SBM solving 2,000-node fully connected MaxCut in 0.5 ms [7]. The 2021 follow-up introduced bSB and dSB; dSB achieved optimal or near-optimal solutions up to 1 million variables [8]. Oshiyama and Ohzeki (2022): SBM ranked first on SK spin glass [41]. Zeng et al. (2024) found bSB achieved ~50× TTS reduction versus D-Wave Advantage on Chimera-graph MaxCut [44]. Against the Lucas taxonomy: strong on MaxCut, SK model, graph partitioning; limited published results on routing and scheduling.

**NEC VA: Weak evidence.** No peer-reviewed independent benchmark was identified [1, 37]. The claimed 300× improvement over traditional SA comes from ICOSA Computing and NEC (2024) in a financial services context [37]. NEC was absent from both the Oshiyama-Ohzeki and Zeng et al. cross-solver benchmarks [1]. The platform's absence from independent comparisons is a significant evidential gap.

**Other platforms.** Hitachi CMOS Annealer, NTT CIM/LASOLV, VeloxQ, and p-bit computing have primarily academic benchmarks with limited or no commercial deployment evidence. Fixstars Amplify functions as middleware rather than a solver, so its performance depends on the backend selected.

#### 4B.3 — Where Quantum-Inspired Outperforms and Underperforms Classical

The pattern is clear and consistent across studies [1, 6, 7, 8, 11, 41, 42, 44].

**Outperform.** Quantum-inspired hardware outperforms classical heuristics (SA, PT-ICM) on dense, fully connected QUBO problems — MaxCut on dense graphs, SK spin glasses, portfolio optimisation with covariance coupling, and dense quadratic assignment [1, 6, 41, 42]. The advantage is concentrated in the dense regime where all-to-all coupling is the native structure, and grows with problem size [6, 7]. For very large problems (10,000+ variables), the specialised hardware architecture provides wall-clock-time advantages over general-purpose CPU implementations of SA [1, 8].

**Underperform.** Quantum-inspired hardware underperforms classical exact solvers (Gurobi, CPLEX) on constrained problems with exploitable structure — tight LP relaxation, decomposable constraint matrices, integer variables with natural branching directions [1, 2, 36]. The fundamental reason is that QUBO encoding destroys the structural information that classical solvers exploit (Cross-cutting principle 2). Additionally, sparse QUBO instances — where the Q-matrix has few non-zero entries — are in the wrong regime for Ising machines, which are architecturally optimised for dense coupling (Cross-cutting principle 1) [1, 6].

**The neutral zone.** For moderately dense, moderately constrained problems (e.g., vehicle routing with 50–200 stops, workforce scheduling with 200–1,000 shifts), the comparison is instance-dependent. The outcome depends on the quality of the QUBO formulation, penalty parameter tuning, and whether the classical solver benefits from a strong LP relaxation [1, 2].

### 4C — Quantum Hardware

#### 4C.1 — D-Wave Quantum Annealing: Trajectory from 2014 to 2025

D-Wave's trajectory through the quantum speedup debate provides the most instructive case study in the field [1, 9, 10, 45, 46, 47, 48].

**Phase 1: No speedup (2014).** Rønnow et al. (2014, Science) found no evidence of quantum speedup on the D-Wave Two against optimised SA and SQA on random Chimera spin glasses [45]. Katzgraber et al. (2014) explained why: these problems lack a finite-temperature phase transition, making them inherently easy classically [46]. This result established the critical principle that problem selection determines speedup outcomes — benchmarks must use classically hard instances.

**Phase 2: Tunnelling advantage on crafted instances (2016).** Denchev et al. (Google/NASA, 2016) reported 10⁸× speedup on "weak-strong cluster" problems designed to favour quantum tunnelling [47]. However, the speedup diminished against better-optimised classical methods, demonstrating that quantum speedup claims are only meaningful against the best known classical baseline.

**Phase 3: Emerging but unconfirmed benefit (2018–2024).** LANL's longitudinal study (Tasseff et al., 2024) found the Advantage Performance Update yielded solutions ~50× faster than classical heuristics on contrived sparse problems, but cautioned that this did not present strong evidence of irrefutable benefit [48]. The hybrid solver became practically competitive on dense QUBO problems, but the QPU's contribution relative to the classical components remained opaque.

**Phase 4: Scaling advantage in approximate optimisation (2025).** Munoz-Bauza and Lidar (2025, Physical Review Letters) demonstrated the first genuine scaling advantage for quantum annealing [9]. Using QAC on Advantage (creating ~1,300 error-suppressed logical qubits), they showed quantum annealing scales more favourably than PT-ICM on 2D spin-glass problems with Sidon-28 disorder at optimality gaps ≥ 1.0% [9]. This is approximate optimisation on carefully constructed problems, but represents a genuine milestone — the first time quantum annealing has demonstrated a scaling exponent advantage over the best known classical heuristic under controlled conditions [9].

**The hybrid solver architecture.** D-Wave's hybrid solver (now branded as part of Stride) handles up to 2 million variables through proprietary classical-QPU decomposition [15]. The solver decomposes large problems into subproblems, routes appropriate subproblems to the QPU, and uses classical methods (tabu search, simulated annealing) for the remainder. The QPU's specific contribution to solution quality is not publicly disclosed, making it difficult to attribute performance to quantum effects versus classical components [1, 2, 15].

**D-Wave's Advantage2.** Generally available since May 2025 with ~4,400 qubits on a Zephyr topology (20-way connectivity). Key improvements: 40% increased energy scale, 75% reduced noise, 2× coherence time [10]. D-Wave reported a 314% increase in solver usage year-over-year [10]. King et al. (2025) made a "beyond-classical" claim for quantum simulation on the Advantage2, but this pertains to spin dynamics simulation, not combinatorial optimisation [49].

#### 4C.2 — Largest QAOA Demonstrations on Real Hardware

Gate-based quantum optimisation has been extensively benchmarked across platforms, with results that are informative but consistently unfavourable relative to other solver families [1, 12, 13, 14, 50, 51, 52, 53].

**IBM platforms.** Pelofske, Bärtschi, and Eidenbenz (2024) executed QAOA on IBM's 127-qubit Eagle and scaled to 156-qubit Heron, testing higher-order Ising spin-glass models at depths p=1 and p=2 [12]. D-Wave quantum annealing outperformed QAOA on every problem instance [12]. Q-CTRL (Sachdeva et al., 2024) used an integrated error-suppression pipeline on IBM Eagle and Heron to achieve approximation ratios above 99.5% on 127- and 156-qubit problems — but without the pipeline, output was indistinguishable from random sampling [50].

**Quantinuum.** He et al. (2025) ran QAOA at depth ℓ=10 on MaxCut with up to 24 logical qubits on H2-1, encoded using an Iceberg error-detection code requiring 813 physical two-qubit gates [51]. Even with error detection, neither encoded nor unencoded QAOA surpassed the classical GW algorithm on real hardware [51]. Noiseless simulation of the same circuits does beat GW at depth ℓ≥6, confirming noise as the binding constraint.

**Cross-platform comparison.** The most comprehensive independent benchmark is Montanez-Barrera et al. (2025), testing 19 QPUs from 5 vendors using linear-ramp QAOA on weighted MaxCut from 5 to 109 qubits [52]. Quantinuum's H2-1 maintained coherent computation on a fully connected 56-qubit MaxCut — the largest fully connected QAOA optimisation on real hardware certified to beat random guessing [52]. IBM Heron could execute up to 10,000 QAOA layers on 1D-chain problems, but meaningful optimisation persisted only to ~300 layers [52]. Rigetti's Ankaa-2 was the lowest-performing platform [52].

**End-to-end benchmarking (March 2026).** Chandarana et al. (2026) tested IBM Heron R3 with a hybrid sequential quantum solver, matching ground-state energy in 14 of 20 instances in under one second — faster than CPU-based SA [53]. However, GPU-accelerated classical solvers matched or surpassed the quantum solver [53]. The conclusion: wall-clock competitiveness with single-core classical methods does not translate to advantage over state-of-the-art classical hardware.

**The critical absent comparison.** No published study directly benchmarks QAOA on real hardware against quantum-inspired solvers (Fujitsu DA, Toshiba SQBM+) on the same instances [1]. The indirect evidence is stark: QAOA handles at most 56 fully connected variables; Fujitsu DA handles 8,192 — a 146× gap. Toshiba's 10 million variable capacity represents a 178,000× gap [1].

#### 4C.3 — PASQAL's Neutral-Atom Architecture for Combinatorial Problems

PASQAL's neutral-atom quantum processors offer a distinctive approach to combinatorial optimisation, with both architectural advantages and fundamental limitations [54, 55, 56].

**Architecture.** PASQAL traps rubidium atoms in optical tweezers arranged in programmable 2D geometries. Qubits are encoded in Rydberg states, with interactions governed by van der Waals forces that naturally create blockade constraints — when two atoms are too close, they cannot both be in the excited state simultaneously [54, 55]. This blockade mechanism maps directly to independent-set constraints: atoms placed at graph vertices with edges defined by blockade radius naturally encode the Maximum Independent Set (MIS) problem [55, 56].

**Current status.** PASQAL's Orion Alpha processor operates with ~100+ qubits in analog mode [55, 56]. The company has installed QPUs at GENCI (France) and Forschungszentrum Jülich (Germany) — the first neutral-atom QPUs deployed in HPC environments [55]. The 2025 roadmap targets a 250-qubit QPU optimised for quantum advantage demonstration on an industry-relevant problem in H1 2026, with scaling to 1,000 physical qubits by end of 2025 and 10,000 by 2028 [55, 56]. Named customers include CMA CGM, Thales, EDF, and BMW [55, 56].

**Benchmarking results.** Montanez-Barrera et al. (2025) benchmarked both PASQAL's Fresnel and QuEra's Aquila on MIS via QAA and QAOA [54]. Fresnel found optimal solutions for problems up to 56 qubits at 2 μs anneal time; Aquila found optima for up to 85 qubits [54]. However, both platforms are currently limited to analog mode — global control pulses applied to all qubits simultaneously — restricting solvable problems to those encodable as MIS on unit-disk graphs [54, 55].

**The QUBO-to-MIS encoding overhead.** General QUBO problems cannot be directly mapped to PASQAL hardware. The path is QUBO → complement graph → MIS, which inverts the sparsity: a sparse QUBO produces a dense complement graph requiring many atoms placed at close range, while a dense QUBO produces a sparse complement amenable to neutral-atom encoding [54]. This encoding introduces overhead and limits practical applicability to problems with natural MIS/independent-set structure [54, 55]. PASQAL's open-source MIS solver library addresses this, with applications to 5G network deployment, satellite mission scheduling (Thales), and EV charging network planning (EDF) [56].

**Assessment.** PASQAL offers a compelling hardware-native path for MIS and graph-based optimisation, but current analog-mode limitation restricts the addressable problem space. The transition to digital mode (individual qubit addressability) and fault tolerance is critical for competing on general combinatorial problems. The 2026 quantum advantage demonstration will be a decisive milestone.

### 4D — Multi-Paradigm Commercial Solvers

#### 4D.1 — D-Wave Stride vs Hexaly vs Quantagonia

Three commercial solvers occupy the emerging multi-paradigm category, each representing a different bet on which paradigm combination matters most [15, 16, 17].

**D-Wave Stride.** Launched September 2024 as the nonlinear-program hybrid solver. Accepts models over list, set, and disjoint-list variables with arbitrary nonlinear objectives — products of 3+ variables, min/max, logical OR — without linearisation [15, 18]. The DAG-based model provides structural visibility for internal decomposition and QPU routing. Since January 2026, ML surrogate models can be embedded directly in the objective [15]. Stride fuses quantum annealing with classical MILP and NLP optimisation. Scale limits: up to 2 million variables via internal decomposition [15, 18].

**Hexaly.** The only commercial solver claiming fully automatic cross-paradigm selection without quantum hardware [16]. Users submit one model in one formalism; Hexaly internally selects from spatial branch-and-bound, simplex, interior-point, automatic Dantzig-Wolfe decomposition, constraint propagation, decision diagrams, local search, and population-based metaheuristics [16]. Over 400 enterprise customers (Amazon, FedEx, Airbus, Bosch) [16]. Native list and set variable support, similar to Stride. Fully closed-source, making paradigm-selection claims unverifiable [16]. Not independently benchmarked on broad Mittelmann-style test sets against Gurobi/CPLEX for pure MIP [16].

**Quantagonia HybridSolver.** German startup (production-deployed with T-Systems and Adesso) accepting standard LP and MIP formats — no reformulation needed [17]. Orchestrates classical heuristics, branch-and-bound, and quantum modules (including D-Wave QPU access) in a two-phase process: parallel primal heuristics generate solutions, then exact methods refine [17]. Closer to CP-SAT's portfolio parallelism philosophy than to Hexaly's paradigm selection [17]. Provides the most accessible entry point for quantum integration without problem reformulation.

**Positioning.** Hexaly bets on classical breadth; Stride bets on quantum-classical depth with structured variables; Quantagonia bets on quantum-enhanced MIP accessibility. None has been independently benchmarked against the others across a common problem set [15, 16, 17].

#### 4D.2 — Stride's DAG-Based Model: Purpose, Structural Visibility, and QPU Contribution

Stride's DAG model is the most architecturally novel aspect of D-Wave's current offering [15, 18].

**Purpose.** The DAG represents the full computational structure of the optimisation model — variables, constants, operations, and their dependencies — as a directed graph. This preserves the problem's mathematical structure (constraint hierarchy, variable types, objective composition) rather than flattening it into a QUBO matrix [15, 18]. The solver can then analyse the DAG to identify decomposition boundaries, select which subproblems to route to QPU versus classical solvers, and reconstruct global solutions from subproblem results [15, 18].

**Structural visibility.** Compared to flat QUBO/BQM, the DAG provides: variable-type semantics (the solver knows which variables represent lists, sets, integers), constraint-objective separation (the solver can distinguish feasibility constraints from the optimisation objective), decomposition hints (weakly connected DAG subgraphs correspond to natural decomposition boundaries), and nonlinearity awareness (the solver can handle min/max/logical operations without linearisation) [15, 18].

**QPU contribution.** D-Wave does not publicly disclose the QPU's specific contribution to Stride's performance. Osaba and Miranda-Rodriguez (2024) provide the most detailed independent analysis, concluding that the QPU is used for dense quadratic subproblems within the decomposition, while classical methods handle constraint satisfaction and solution assembly [57]. The business value in current deployments comes primarily from the structured-variable formulation and hybrid architecture, not from demonstrated quantum speedup [15, 18].

**Solve times.** On Taillard benchmark instances for quadratic assignment, Stride was the only solver finding feasible solutions for N=150 and N=256 instances, beating or tying all other approaches on smaller instances [15]. Typical solve times range from seconds (small problems) to minutes (large problems), with QPU calls occurring every few seconds within the hybrid loop [15, 18].

#### 4D.3 — External Solver Pluggability and Local Execution

**External solver integration.** Stride's architecture operates as a cloud service on D-Wave's Leap platform. External solvers can plug in at the BQM/QUBO level — any solver accepting BQM format can substitute for D-Wave's QPU within the hybrid workflow via Ocean SDK's `dwave-hybrid` package [15, 18]. However, the orchestration intelligence (decomposition logic, QPU-vs-classical routing, solution assembly) is proprietary and cloud-only [15, 18]. This means third-party quantum-inspired solvers (Fujitsu DA, Toshiba SQBM+) can be used as subproblem solvers within a D-Wave-orchestrated workflow, but the orchestration itself cannot be replicated locally.

**Local execution.** The Ocean SDK's classical components (samplers, embedding tools, problem formulation) run locally. The `dwave-neal` package provides a local simulated annealing sampler for testing without cloud access. However, Stride's full hybrid solving — including the proprietary decomposition and QPU routing — requires the Leap cloud platform [15, 18].

#### 4D.4 — Open-Source and Academic Equivalents

No open-source or academic tool replicates the full functionality of Stride or Hexaly [15, 16, 22, 23].

**Closest academic equivalent.** The ProvideQ toolbox (KIT, Germany) is the most conceptually aligned project, implementing Meta-Solver strategies that decompose optimisation problems into classical and quantum subroutines using decision-tree routing [22, 23]. The follow-on QuSol project (BMBF-funded, 2025–2027, with Infineon partnership) continues this work [22]. ProvideQ demonstrates the concept on VRP instances using Qiskit-based QAOA subroutines, but acknowledges that "more sophisticated hardware is required to make their performance competitive" [22, 23]. QHyper (AGH University Kraków, 2024–2025) provides a unified API for QAOA, D-Wave, and Gurobi with automatic QUBO conversion, but does not implement automatic solver selection [58].

**Practical open-source stack.** For practitioners building a hybrid quantum-classical optimisation pipeline today, the practical stack is: Python-MIP or PuLP for MILP formulation → Gurobi/CPLEX or HiGHS for exact solving → D-Wave Ocean SDK for QUBO formulation and hybrid solving → Fixstars Amplify for multi-backend Ising machine access → NetworkX for graph preprocessing → custom LNS/fix-and-optimise wrappers for decomposition. This stack provides no automatic paradigm selection — the user must manually choose formulation and solver for each problem.

### 4E — Auto-Orchestration Frontier

#### 4E.1 — Distance to Automatic Paradigm/Decomposition/Solver Selection

Fully automatic cross-paradigm orchestration remains an estimated 10+ years away, blocked by three structural barriers [19, 20, 21, 22, 23].

**Within-paradigm selection is mature.** SATzilla won gold across all SAT Competition tracks in 2012 by using empirical hardness models to select among SAT solvers [19]. AutoFolio (Lindauer et al., 2015) generalised this with automatic configuration via SMAC [19]. SUNNY-CP won gold at the MiniZinc Challenge Open track 2015–2017 using k-NN portfolio scheduling across CP solvers [19]. These systems share a critical limitation: they select among solvers accepting the same input format [19].

**Automatic decomposition detection.** GCG 4.0 (SCIP Optimisation Suite 10.0, November 2025) automatically analyses a MIP's constraint matrix using multiple detector plugins that identify bordered block-diagonal structures suitable for Dantzig-Wolfe or Benders decomposition [29]. With 7,488 commits and continuous development since 2010, GCG represents the high-water mark for open-source automatic decomposition [29]. Mitrai and Daoutidis (Minnesota, 2024) apply graph neural networks to predict whether decomposition will benefit a given MIP [59].

**Three structural barriers to cross-paradigm orchestration.**

*Barrier 1: The reformulation wall.* Switching from MIP to CP requires recognising combinatorial structure within linear constraints and re-expressing it as global constraints. The reverse requires linearisation with Big-M formulations. Neither direction is lossless or automatable in the general case [19, 20].

*Barrier 2: The feature generalisation ceiling.* Cenikj et al. (2025) demonstrated that none of the tested feature-based algorithm selection models — classical ELA, Topological Landscape Analysis, DeepELA, TransOptAS, or Doe2Vec — outperformed a single-best-solver baseline on out-of-distribution data [20]. Cross-paradigm features would need to capture properties meaningful for MIP, CP, and metaheuristic solvers simultaneously — a representation that does not currently exist [20].

*Barrier 3: Missing cross-paradigm benchmarks.* Building such a benchmark requires reformulating problem instances for each paradigm, running diverse solvers, and including reformulation costs in timing — a massive computational undertaking that no group has attempted [21]. Without benchmarks, ML-based approaches cannot be trained or evaluated [21].

**The most promising near-term direction** is LLM-based autoformulation (emerging at ICML/ICLR 2025), which translates natural-language problem descriptions into mathematical programs. However, current systems assume MIP output and do not select between paradigms [19].

---

## Reference List

[1] Mohseni, M. et al. "Ising machines as hardware solvers of combinatorial optimization problems." Nature Reviews Physics, 4, 363–381, 2022. https://www.nature.com/articles/s42254-022-00440-8. Note: This comprehensive review by Mohseni et al. is the primary source for the solver hierarchy framework and cross-paradigm comparison structure used throughout Part 4.

[2] Quinton, F. A. et al. "Quantum annealing applications, challenges and limitations for optimisation problems compared to classical solvers." Scientific Reports, 15, 96220, 2025. https://www.nature.com/articles/s41598-025-96220-2

[3] Blekos, K. et al. "A review on Quantum Approximate Optimization Algorithm and its variants." Physics Reports, 1068, 1–127, 2024. https://www.sciencedirect.com/science/article/pii/S0370157323003739

[4] Wolsey, L. A. et al. "Last fifty years of integer linear programming: A focus on recent practical advances." European Journal of Operational Research, 2024. https://www.sciencedirect.com/science/article/pii/S0377221724008877

[5] Bixby, R. E. "A brief history of linear and mixed-integer programming computation." Documenta Mathematica, Extra Volume ISMP, 107–121, 2012. https://www.math.uni-bielefeld.de/documenta/vol-ismp/25_bixby-robert.pdf

[6] Aramon, M. et al. "Physics-inspired optimization for quadratic unconstrained problems using a Digital Annealer." Frontiers in Physics, 7, 48, 2019. https://www.frontiersin.org/articles/10.3389/fphy.2019.00048/full

[7] Goto, H. et al. "Combinatorial optimization by simulating adiabatic bifurcations in nonlinear Hamiltonian systems." Science Advances, 5(4), eaav2372, 2019. https://www.science.org/doi/10.1126/sciadv.aav2372

[8] Goto, H. et al. "High-performance combinatorial optimization based on classical mechanics." Science Advances, 7(6), eabe7953, 2021. https://www.science.org/doi/10.1126/sciadv.abe7953

[9] Munoz-Bauza, H. & Lidar, D. A. "Scaling advantage in approximate optimization with quantum annealing." Physical Review Letters, 134(16), 160601, 2025. https://arxiv.org/abs/2401.07184

[10] D-Wave Quantum. "D-Wave Announces Advancements in Annealing and Gate-Model Quantum Computing Technologies." January 2026. https://www.dwavequantum.com/company/newsroom/press-release/

[11] Mohseni, M. et al. "Ising machines as hardware solvers of combinatorial optimization problems." Nature Reviews Physics, 4, 363–381, 2022. https://www.nature.com/articles/s42254-022-00440-8

[12] Pelofske, E., Bärtschi, A. & Eidenbenz, S. "Quantum Annealing vs. QAOA: 127 Qubit Higher-Order Ising Problems on NISQ Computers." ISC High Performance 2023 / npj Quantum Information, 2024. https://arxiv.org/abs/2301.00520

[13] He, Z. et al. "Performance of quantum approximate optimization with quantum error detection." Communications Physics, 8, 2136, 2025. https://www.nature.com/articles/s42005-025-02136-w

[14] Harrigan, M. P. et al. "Quantum approximate optimization of non-planar graph problems on a planar superconducting processor." Nature Physics, 17, 332–336, 2021. https://www.nature.com/articles/s41567-020-01105-y

[15] D-Wave Documentation. "Leap Service's Hybrid Solvers." https://docs.dwavequantum.com/en/latest/industrial_optimization/leap_hybrid.html

[16] Hexaly (formerly LocalSolver). Product documentation, 2024–2026. https://www.hexaly.com

[17] Quantagonia. "Solving QUBOs to Proven Optimality." Technical blog series, 2022–2025. https://www.quantagonia.com/blog

[18] D-Wave Press Release. "D-Wave Introduces New Hybrid Quantum Solver at Qubits 2024." September 2024. https://www.dwavequantum.com/company/newsroom/press-release/

[19] Kerschke, P. et al. "Automated Algorithm Selection: Survey and Perspectives." Evolutionary Computation, 27(1), 3–45, 2019. MIT Press. https://direct.mit.edu/evco/article/27/1/3/1083/Automated-Algorithm-Selection-Survey-and

[20] Cenikj, G. et al. "Landscape features in single-objective continuous optimization: Have we hit a wall in algorithm selection generalization?" Swarm and Evolutionary Computation, 2025. https://www.sciencedirect.com/journal/swarm-and-evolutionary-computation

[21] ASlib Benchmark Library. Bischl, B. et al. "ASlib: A Benchmark Library for Algorithm Selection." Artificial Intelligence, 237, 41–58, 2016. https://github.com/coseal/aslib_data

[22] ProvideQ Toolbox. Eichhorn, D. et al. "ProvideQ: A Quantum Optimization Toolbox." arXiv:2507.07649, July 2025. https://arxiv.org/abs/2507.07649

[23] QuSol Project. KIT, BMBF-funded (2025–2027), with Infineon partnership. https://www.qusol.kit.edu/

[24] Krupke, D. "The CP-SAT Primer." 2024. https://d-krupke.github.io/cpsat-primer

[25] MiniZinc Challenge Results, 2018–2025. https://www.minizinc.org/challenge.html

[26] Fujitsu. "Third-generation Digital Annealer Technical Introduction." Fujitsu technical white paper, 2019. https://www.fujitsu.com/global/services/business-services/digital-annealer/

[27] Könz, M. S. et al. "Embedding overhead scaling of optimization problems in quantum annealing." PRX Quantum, 2(4), 040322, 2021. https://journals.aps.org/prxquantum/abstract/10.1103/PRXQuantum.2.040322

[28] ERGO-Code/HiGHS GitHub Discussion #1683. "Do we know why open source MIP solvers are significantly slower than commercial ones?" 2024. https://github.com/ERGO-Code/HiGHS/discussions/1683

[29] SCIP Optimization Suite / GCG 4.0. https://www.scipopt.org. See also: https://github.com/scipopt/gcg

[30] Toshiba Digital Solutions. "SQBM+ Version 2 supports 10 million variables." Toshiba Press Release, November 2023. https://www.global.toshiba/ww/products-solutions/ai/sqbm.html

[31] Kanao, T. & Goto, H. "Tabu-Enhanced Simulated Bifurcation for combinatorial optimization." Communications Physics, 9, 2538, 2026. https://www.nature.com/articles/s42005-026-02538-w

[32] McGeoch, C. C. & Bernstein, E. "Milestones on the Quantum Utility Highway: Quantum Annealing Case Study." ACM Trans. Quantum Computing, 5(2), 1–32, 2023. https://dl.acm.org/doi/10.1145/3674150

[33] Bixby, R. E. "A brief history of linear and mixed-integer programming computation." Documenta Mathematica, Extra Volume ISMP, 107–121, 2012. https://www.math.uni-bielefeld.de/documenta/vol-ismp/25_bixby-robert.pdf

[34] Großmann, E., Langedal, K. & Schulz, C. "A Comprehensive Survey of Data Reduction Rules for the Maximum Weighted Independent Set Problem." arXiv:2412.09177, December 2024. https://arxiv.org/abs/2412.09177

[35] Geißler, F. et al. "Quantum Portfolio Optimization: An Extensive Benchmark." arXiv:2509.17876, 2025. https://arxiv.org/abs/2509.17876

[36] Krol, A. et al. "An optimization case study for solving a transport robot scheduling problem on quantum-hybrid and quantum-inspired hardware." Scientific Reports, 13, 18310, 2023. https://www.nature.com/articles/s41598-023-45368-2

[37] NEC Corporation. "NEC to launch simulated annealing service with up to 300,000 bits." NEC Press Release, August 2022. https://www.nec.com/en/press/202208/global_20220829_01.html

[38] Inagaki, T. et al. "A coherent Ising machine for 2000-node optimization problems." Science, 354, 603–606, 2016. https://www.science.org/doi/10.1126/science.aah4243

[39] Matsubara, S. et al. "Digital Annealer for Max-Cut: evaluations on G-set benchmark." ASP-DAC 2020 proceedings. https://ieeexplore.ieee.org/document/9045200

[40] Shaglel, A. et al. "A comprehensive benchmark of an Ising machine on the Max-Cut problem." arXiv:2507.22117, 2025. https://arxiv.org/abs/2507.22117

[41] Oshiyama, H. & Ohzeki, M. "Benchmark of quantum-inspired heuristic solvers for QUBO." Scientific Reports, 12, 2146, 2022. https://www.nature.com/articles/s41598-022-06070-5

[42] Jiang, S. et al. "Comparative studies of quantum annealing, digital annealing, and classical solvers." arXiv:2509.09862, 2024. https://arxiv.org/abs/2509.09862

[43] Şeker, Ş. et al. "Routing and wavelength assignment with protection: A QUBO approach enabled by Digital Annealer technology." IISE Transactions, 56(2), 156–171, 2024. https://www.tandfonline.com/doi/full/10.1080/24725854.2023.2210748

[44] Zeng, J. et al. "Performance of quantum annealing inspired algorithms for combinatorial optimization problems." Communications Physics, 7, 1705, 2024. https://www.nature.com/articles/s42005-024-01705-5

[45] Rønnow, T. F. et al. "Defining and detecting quantum speedup." Science, 345(6195), 420–424, 2014. https://www.science.org/doi/10.1126/science.1252319

[46] Katzgraber, H. G., Hamze, F. & Andrist, R. S. "Glassy Chimeras could be blind to quantum speedup." Physical Review X, 4(2), 021008, 2014. https://journals.aps.org/prx/abstract/10.1103/PhysRevX.4.021008

[47] Denchev, V. S. et al. "What is the computational value of finite-range tunneling?" Physical Review X, 6(3), 031015, 2016. https://journals.aps.org/prx/abstract/10.1103/PhysRevX.6.031015

[48] Tasseff, B. et al. "On the emerging potential of quantum annealing hardware for combinatorial optimization." Journal of Heuristics, 30, 325–358, 2024. https://link.springer.com/article/10.1007/s10732-024-09525-2

[49] King, A. D. et al. "Beyond-classical computation in quantum simulation." Science, 388, 199–204, 2025. https://www.science.org/doi/10.1126/science.ado6285

[50] Sachdeva, R. et al. (Q-CTRL). "Integrated error-suppressed pipeline for quantum optimization at the 156-qubit scale." arXiv:2406.01743, 2024. https://arxiv.org/abs/2406.01743

[51] He, Z. et al. "Performance of quantum approximate optimization with quantum error detection." Communications Physics, 8, 2136, 2025. https://www.nature.com/articles/s42005-025-02136-w

[52] Montanez-Barrera, J. A. et al. "Toward a linear-ramp QAOA protocol: evidence of a scaling advantage in solving some combinatorial optimization problems." arXiv:2502.06471, 2025. https://arxiv.org/abs/2502.06471

[53] Chandarana, P. et al. "The Quest for Quantum Advantage in Combinatorial Optimization: End-to-end Benchmarking." arXiv:2603.13607, March 2026. https://arxiv.org/abs/2603.13607

[54] Montanez-Barrera, J. A. et al. "Benchmarking neutral atom-based quantum processors at scale." arXiv:2511.22967, 2025. https://arxiv.org/abs/2511.22967

[55] PASQAL. "Pasqal Releases 2025 Roadmap Showcasing Upgradable Platform." June 2025. https://www.pasqal.com/newsroom/pasqal-releases-2025-roadmap/

[56] PASQAL. "Maximum Independent Set solver library." GitHub. https://github.com/pasqal-io/maximum-independent-set

[57] Osaba, E. & Miranda-Rodriguez, E. "A Comprehensive Analysis of D-Wave's Hybrid Quantum Solvers." arXiv:2410.07980, October 2024. https://arxiv.org/abs/2410.07980

[58] QHyper. Python library for quantum and classical solver access. AGH University Kraków, 2024–2025. https://github.com/qc-lab/QHyper

[59] Mitrai, I. & Daoutidis, P. "Taking the human out of decomposition-based optimization via AI, Part I: Learning when to decompose." Computers & Chemical Engineering, 2024. https://www.sciencedirect.com/science/article/pii/S0098135424000206

---

*End of Part 4 — The Solver Landscape*
*Total scope: 14 questions answered (4A.1–4A.2, 4B.1–4B.3, 4C.1–4C.3, 4D.1–4D.4, 4E.1), covering the complete solver ecosystem from classical through quantum-inspired to quantum hardware and multi-paradigm commercial solvers.*