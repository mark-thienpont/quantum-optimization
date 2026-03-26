# Part 1 — Mathematical Foundations & Complexity Theory

**Quantum & Classical Combinatorial Optimization — Integrated Report Series**

**Author:** Mark Thienpont
**Date:** March 2026
**Scope:** The theoretical underpinnings and limits that govern everything else in combinatorial optimization — from the hierarchy of mathematical programming paradigms to the complexity-theoretic barriers facing quantum approaches.

---

## Table of Contents

1. Executive Summary
2. Terminology List
3. Main Text
   - 1.1 — The Complete Landscape of Mathematical Programming Paradigms
   - 1.2 — BQP vs NP: The Complexity-Theoretic Relationship
   - 1.3 — Instance-Specific vs Worst-Case Quantum Advantage
   - 1.4 — Five Theoretical Barriers to Gate-Based Quantum Optimization
   - 1.5 — The LP Relaxation Gap as Primary Predictor of MILP Difficulty
   - 1.6 — Pre-Estimating Tractability: The Five-Minute Test
4. Reference List

---

## Executive Summary

This report establishes the mathematical and complexity-theoretic foundations upon which all subsequent parts of this series rest. Six questions are addressed, moving from the broadest landscape of optimization paradigms to the practical question of whether a given problem instance is likely to be tractable.

The landscape of mathematical programming encompasses over twenty distinct paradigms, from Linear Programming through to tensor network optimization, each suited to different structural characteristics of optimization problems [1, 2, 3]. These paradigms are not alternatives in a simple sense — they form a nested hierarchy of increasing generality and computational cost, and the most powerful modern solvers combine multiple paradigms rather than relying on any single one [4, 5, 6].

The complexity-theoretic relationship between quantum computing and NP-hard optimization is unambiguous in its high-level implications: the widely held conjecture that NP ⊄ BQP means quantum computers are not expected to efficiently solve NP-complete problems in general [7, 8, 9]. This does not rule out instance-specific or heuristic advantages, but it places a firm ceiling on the theoretical promise of quantum optimization. As of early 2026, no quantum computer has demonstrated a practically relevant speedup over best-in-class classical methods for any real-world optimization problem [10, 11, 12].

Gate-based quantum optimization faces five well-characterised theoretical barriers: barren plateaus in variational landscapes [13, 14], the Overlap Gap Property for random combinatorial instances [15], the noise–depth trade-off on NISQ hardware [16, 17], classical simulability at current circuit scales [18], and the absence of fault-tolerant hardware [19, 20]. These barriers are not merely engineering challenges — several reflect fundamental mathematical limitations that no hardware improvement alone can overcome.

The LP relaxation gap remains the single most important practical predictor of MILP difficulty, determining how effectively branch-and-bound can prune the search tree [2, 3, 21]. However, it is not a universal indicator: model symmetry, constraint density, and coefficient structure also play critical roles [21, 22]. For practitioners, a set of quick heuristic indicators — the "Five-Minute Test" — can distinguish likely-tractable from likely-intractable instances before committing to solver implementation.

The cross-cutting principle threaded through this entire Part is that no demonstrated quantum advantage exists for optimization as of early 2026 (Cross-cutting principle 3), and that designing classically while preparing for quantum remains the strategically sound posture (Cross-cutting principle 8).

---

## Terminology List

| Term | Definition |
|------|-----------|
| **Answer Set Programming (ASP)** | A declarative logic programming paradigm using stable models and negation-as-failure for nonmonotonic reasoning. |
| **Approximation ratio** | The ratio of a heuristic solution's objective value to the true optimum, used to measure solution quality for NP-hard problems [23]. |
| **Barren plateau** | A phenomenon in variational quantum algorithms where cost function gradients vanish exponentially with system size, rendering classical parameter optimization intractable [13, 14]. |
| **Big-M linearisation** | A technique for encoding logical constraints (if-then, either-or) in MILP by introducing a large constant M; produces weak LP relaxations. |
| **Bilevel programming** | Optimisation with a nested inner problem (follower) within an outer problem (leader), modelling Stackelberg games and mechanism design. |
| **Bond dimension** | In tensor network methods, the parameter controlling the amount of information (entanglement) flowing between adjacent tensors; higher values increase accuracy but also computational cost. |
| **BQP (Bounded-Error Quantum Polynomial Time)** | The complexity class of decision problems solvable by a quantum computer in polynomial time with error probability ≤ 1/3 [7, 8]. |
| **Branch-and-bound** | The fundamental algorithm for solving MILPs: recursively partitions the feasible region by branching on fractional variables and prunes subproblems using LP relaxation bounds [2, 3]. |
| **Branch-and-cut** | Branch-and-bound enhanced with cutting planes that tighten the LP relaxation at each node of the search tree [3]. |
| **Branch-and-price** | Branch-and-bound combined with column generation for problems with block-diagonal structure. |
| **CDCL (Conflict-Driven Clause Learning)** | The algorithmic paradigm underlying modern SAT solvers, using conflict analysis and non-chronological backjumping. |
| **Classical simulability** | The property that a quantum circuit's output can be efficiently reproduced by classical computation, negating any quantum advantage [18]. |
| **Column generation** | A technique for solving large-scale LPs/MILPs where the full set of variables is exponentially large; generates promising variables (columns) on demand. |
| **Constraint Programming (CP)** | A paradigm using domain-based reasoning and global constraints (allDifferent, cumulative, circuit) to solve combinatorial problems directly in the discrete domain [4, 5]. |
| **Convex optimisation** | Optimisation where the objective is convex and the feasible region is a convex set, guaranteeing any local optimum is the global optimum. |
| **CP-SAT** | Google's hybrid solver combining Constraint Programming propagation, SAT-style conflict-driven clause learning, and LP relaxation; gold medallist at MiniZinc Challenge 2018–2025 [4, 5, 6]. |
| **Cutting plane** | A valid linear inequality added to tighten the LP relaxation of a MILP without removing any integer-feasible point [3]. |
| **Dantzig-Wolfe decomposition** | A reformulation technique exploiting block-diagonal structure by replacing original variables with convex combinations of subproblem extreme points. |
| **Derivative-free optimisation** | Methods for optimising functions where no gradient information is available (black-box functions, simulation outputs). |
| **Distributionally Robust Optimisation (DRO)** | Optimisation against the worst-case probability distribution within an ambiguity set; bridges stochastic and robust optimisation. |
| **Dynamic Programming (DP)** | An algorithmic paradigm that decomposes problems into overlapping sub-problems, solving each once and caching results. |
| **Fault-tolerant quantum computing** | Quantum computation using quantum error correction to suppress errors below threshold, enabling arbitrarily long computations; not yet achieved at useful scale [19, 20]. |
| **Global constraint** | A high-level constraint in CP that captures complex combinatorial structure with specialised propagation algorithms (e.g., allDifferent, cumulative). |
| **Grover's algorithm** | A quantum search algorithm providing a quadratic speedup (√N vs N) for unstructured search; insufficient to place NP-complete problems in BQP [7, 8]. |
| **Integrality gap** | The ratio between the optimal integer solution and the optimal LP relaxation solution; a measure of relaxation tightness [21, 24]. |
| **Ising model** | A physics model of interacting binary spins (σ ∈ {-1, +1}) with Hamiltonian H(σ) = Σ Jᵢⱼσᵢσⱼ + Σ hᵢσᵢ; mathematically equivalent to QUBO [25, 26]. |
| **Lazy Clause Generation (LCG)** | A technique used in CP-SAT where every constraint propagation failure is recorded as a learned clause, combining CP and SAT reasoning [4, 27]. |
| **LP relaxation** | The linear programming problem obtained by removing integrality constraints from a MILP; provides bounds for branch-and-bound [2, 3, 21]. |
| **Matrix Product State (MPS)** | A tensor network ansatz representing quantum states as a chain of small tensors; the foundation for tensor network optimisation methods. |
| **MILP (Mixed-Integer Linear Programming)** | Optimisation with a linear objective and constraints where some variables must take integer values; NP-hard in general [2, 3]. |
| **MINLP (Mixed-Integer Nonlinear Programming)** | MILP with nonlinear objective or constraints; the most general standard optimisation class. |
| **NISQ (Noisy Intermediate-Scale Quantum)** | The current era of quantum devices with 50–1,000+ qubits but without fault tolerance, subject to noise and decoherence [16, 17]. |
| **NP-hard** | A complexity class of problems at least as hard as the hardest problems in NP; no known polynomial-time algorithm exists for any NP-hard problem [7]. |
| **Overlap Gap Property (OGP)** | A structural property of certain random optimisation problems implying that stable algorithms (including QAOA at bounded depth) cannot find near-optimal solutions [15]. |
| **P** | The complexity class of decision problems solvable by a deterministic Turing machine in polynomial time [7]. |
| **Penalty term** | In QUBO formulation, a term added to the objective to encode constraints; requires careful tuning of the penalty coefficient λ [25, 26]. |
| **Positive semidefinite (PSD)** | A matrix property (all eigenvalues ≥ 0) required for convexity of quadratic objectives; central to QP and SDP. |
| **PUBO/HUBO** | Polynomial/Higher-Order Unconstrained Binary Optimisation; extends QUBO to polynomial terms of degree ≥ 3, typically requiring quadratisation for hardware execution [25, 26]. |
| **QAOA (Quantum Approximate Optimization Algorithm)** | A hybrid quantum-classical variational algorithm using alternating cost and mixer unitaries with classically optimised parameters [28]. |
| **QMA (Quantum Merlin-Arthur)** | The quantum analogue of NP; the class of problems verifiable by a quantum computer given a quantum proof [7]. |
| **QUBO (Quadratic Unconstrained Binary Optimisation)** | Minimisation of xᵀQx over binary variables x ∈ {0,1}ⁿ; the native input format for quantum annealers and quantum-inspired hardware [25, 26]. |
| **Quadratic Programming (QP)** | Optimisation with a quadratic objective and linear constraints; polynomial-time solvable when convex. |
| **Quadratisation** | The process of reducing higher-order (PUBO/HUBO) terms to quadratic (QUBO) by introducing auxiliary variables [25]. |
| **Quantum annealing** | A specialised quantum computing approach that finds low-energy states by slowly evolving a quantum system from an easy-to-prepare initial state to one encoding the optimisation problem [26, 29]. |
| **Quantum tunnelling** | A quantum mechanical phenomenon allowing a system to traverse energy barriers that classical thermal fluctuations cannot efficiently overcome [26, 29]. |
| **Robust optimisation** | Optimisation guaranteeing feasibility for all realisations of uncertain parameters within a defined uncertainty set. |
| **SAT (Boolean Satisfiability)** | The problem of determining whether a Boolean formula in conjunctive normal form is satisfiable; the canonical NP-complete problem. |
| **SDP (Semidefinite Programming)** | Optimisation over positive semidefinite matrices; provides the strongest polynomial-time relaxations for many NP-hard combinatorial problems [30]. |
| **SOCP (Second-Order Cone Programming)** | Optimisation with second-order cone constraints (Euclidean norm bounds); more general than QP, less general than SDP. |
| **Stochastic programming** | Optimisation under uncertainty described by probability distributions, typically in a two-stage (here-and-now / wait-and-see) framework. |
| **Tensor network** | A structured decomposition of high-dimensional tensors as networks of smaller tensors; used for quantum state representation and classical simulation of quantum algorithms. |
| **Totally unimodular (TU)** | A matrix property ensuring LP relaxations automatically yield integer solutions; characteristic of network flow problems. |
| **VQE (Variational Quantum Eigensolver)** | A generalisation of QAOA with flexible circuit architecture; originally designed for quantum chemistry applications. |

---

## Main Text

### 1.1 — The Complete Landscape of Mathematical Programming Paradigms

The field of mathematical optimisation encompasses over twenty distinct paradigms, each bringing a different lens to the problem of finding the best solution from a set of alternatives subject to constraints. Understanding this landscape is essential because the choice of paradigm is often more consequential than the choice of solver — a problem formulated in the wrong paradigm may be intractable, while the same problem in the right paradigm may be trivial.

**The continuous hierarchy.** Continuous optimisation paradigms form a nested hierarchy of increasing generality and computational cost. Linear Programming (LP), introduced by Dantzig in 1947 [1], minimises a linear objective subject to linear constraints and is solvable in polynomial time; modern solvers handle problems with millions of variables routinely [2, 3]. Quadratic Programming (QP) extends LP by allowing a quadratic objective while keeping constraints linear; when the quadratic term is convex (positive semidefinite), the problem has a unique global optimum solvable in polynomial time. The Markowitz mean-variance portfolio model is the canonical QP application. Second-Order Cone Programming (SOCP) further generalises QP by allowing constraints on Euclidean norms, capturing robust design and distance optimisation problems. At the apex of the convex hierarchy sits Semidefinite Programming (SDP), which optimises over positive semidefinite matrices and provides the best known polynomial-time approximations for many NP-hard problems — notably the Goemans-Williamson 0.878-approximation for Max-Cut [30]. However, SDP's practical scalability is limited to matrix dimensions of roughly 5,000–10,000 due to the cost of interior-point methods.

The golden rule is to use the simplest paradigm that captures the problem's structure, because simpler paradigms have faster, more reliable solvers.

**Discrete and integer optimisation.** When decisions must be binary, integer-valued, or chosen from a finite set, the problem enters NP-hard territory. Mixed-Integer Linear Programming (MILP) is the most widely used paradigm in operations research and industry, combining linear constraints with integrality requirements on some variables [2, 3]. MILP solver speed has improved by a factor of approximately 2,000,000× since 1991, combining hardware and algorithmic gains [2, 31]. A recent 50-year retrospective by Wolsey et al. (2024) provides a comprehensive survey of these advances in cuts, heuristics, decomposition, and solver architecture [3]. Set covering, packing, and partitioning problems are technically MILP special cases but are important enough to warrant separate treatment — their binary incidence structure is exploited by column generation and branch-and-price algorithms. Network flow problems enjoy a remarkable structural property: their constraint matrices are totally unimodular, meaning LP relaxations automatically yield integer solutions, and dedicated network simplex algorithms solve them 10–100× faster than general LP.

**Constraint and logic-based paradigms.** When problems are dominated by logical rules and complex combinatorial structures, Constraint Programming (CP) often outperforms MILP dramatically [4, 5]. CP works directly in the discrete domain using global constraints with specialised propagation algorithms. Google's CP-SAT, the leading open-source hybrid solver, blends CP, SAT-style conflict-driven clause learning via Lazy Clause Generation [27], and LP relaxation, winning gold at the MiniZinc Challenge from 2018 through 2025 [5, 6]. Boolean Satisfiability (SAT) and its optimisation extension MAX-SAT are solved by modern CDCL solvers handling formulas with millions of variables. Satisfiability Modulo Theories (SMT) extends SAT with richer mathematical theories, while Answer Set Programming (ASP) handles nonmonotonic reasoning through stable models.

**Binary and physics-inspired paradigms.** QUBO minimises xᵀQx over binary variables by absorbing all constraints into penalty terms — this is the native language of quantum annealers and quantum-inspired hardware [25, 26]. The Ising model is mathematically equivalent via the substitution x = (σ+1)/2 [25, 26]. PUBO/HUBO extends QUBO to higher-order polynomial terms, typically requiring quadratisation for hardware execution [25]. Gate-based quantum optimisation operates through QAOA [28] and VQE, both variational algorithms with classically optimised parameters. Tensor network methods use Matrix Product States to represent and solve combinatorial problems on classical hardware, with bond dimension controlling the accuracy–cost trade-off.

**Optimisation under uncertainty.** Stochastic programming optimises decisions under probabilistic uncertainty using scenario-based two-stage models. Robust optimisation guarantees worst-case feasibility without requiring probability distributions; distributionally robust optimisation (DRO) bridges the two by optimising against worst-case distributions within an ambiguity set.

**Advanced paradigms.** Multi-objective optimisation finds Pareto-optimal sets trading off conflicting objectives. Bilevel programming nests an inner optimisation within an outer one, modelling Stackelberg games. Tensor network optimisation, Sum-of-Squares hierarchies, and derivative-free methods round out the landscape.

**Paradigm relationships.** The paradigms are not isolated alternatives but form a web of relationships. LP is the foundation: every MILP solver uses LP relaxation internally [2, 3]. SDP provides the best relaxations for many NP-hard combinatorial problems [30]. QUBO is NP-hard universal — any problem in NP can be encoded as QUBO — but this universality comes at the cost of destroying exploitable structure (see Part 2 for the full analysis) [25, 26]. The most powerful modern approaches combine paradigms: CP-SAT integrates CP, SAT, and LP [4, 5]; Logic-Based Benders Decomposition combines MILP masters with CP subproblems, achieving 1,000× speedups on planning-and-scheduling problems [32]; and commercial multi-paradigm solvers like D-Wave Stride, Hexaly, and Quantagonia internally orchestrate across multiple paradigms [33, 34, 35].

The emerging category of commercial multi-paradigm solvers represents a new frontier. Hexaly claims fully automatic cross-paradigm selection across spatial branch-and-bound, simplex, constraint propagation, decision diagrams, and metaheuristics. D-Wave's Stride fuses quantum annealing with classical MILP and nonlinear programming [33, 34]. Quantagonia's HybridSolver coordinates classical heuristics, branch-and-bound, and quantum modules within an MIP-oriented framework [35]. However, fully automatic cross-paradigm orchestration — a meta-solver that analyses an arbitrary problem and selects the best paradigm — remains an estimated 10+ years away due to three structural barriers: the reformulation wall (switching between paradigms is not lossless or automatable), the feature generalisation ceiling (a 2025 study by Cenikj et al. demonstrated that no tested feature-based selection model outperformed a single-best-solver baseline on out-of-distribution data [36]), and the absence of cross-paradigm benchmarks [37].

### 1.2 — BQP vs NP: The Complexity-Theoretic Relationship

The relationship between quantum computing and NP-hard optimisation is one of the most important questions in theoretical computer science, and its implications for the field of quantum optimisation are often misunderstood or oversimplified.

**The key classes.** BQP (Bounded-Error Quantum Polynomial Time) is the class of decision problems solvable by a quantum computer in polynomial time with error probability at most 1/3 — the quantum analogue of the classical class BPP [7, 8]. NP is the class of problems whose solutions can be verified in polynomial time by a deterministic machine. The known containment relationships are P ⊆ BPP ⊆ BQP ⊆ AWPP ⊆ PP ⊆ PSPACE [7, 8]. Crucially, NP ⊄ BQP is widely conjectured — that is, quantum computers are not believed to be able to efficiently solve all NP problems [7, 8, 9].

**Oracle evidence.** The strongest formal evidence supporting this conjecture comes from oracle separations. Bennett et al. (1997) showed that there exists an oracle A such that NPᴬ ⊄ BQPᴬ — informally, a quantum computer cannot find a needle in an exponentially large haystack in polynomial time [9]. This formalises a critically important principle: a quantum computer can only solve a given search problem efficiently if it can exploit that problem's structure [9]. Watrous (2008) in his comprehensive survey noted that there is "little hope and no indication whatsoever" that NP-complete problems have sufficient structure for efficient quantum solution [8].

**The Raz-Tal result.** In 2018, Raz and Tal proved that relative to a random oracle, BQP is not contained in the polynomial hierarchy (PH) [38]. This demonstrates that quantum computers can solve problems outside the entire polynomial hierarchy — but provides no evidence that these capabilities extend to NP-complete problems. The relationship between BQP and NP remains formally open, but the consensus is strongly against containment [7, 8].

**Implications for optimisation.** Since QUBO is NP-hard [25] and the general class of NP-hard problems is believed to lie outside BQP, quantum computers are not expected to provide exponential speedups for arbitrary QUBO instances. Grover's algorithm provides at most a quadratic speedup (√N vs N) for unstructured search [7, 8], which is provably optimal for oracle models. Given that quantum gates are approximately 10⁶× slower than classical CPU operations [10], the quadratic speedup is insufficient to overcome the gate-speed disadvantage for problems where classical heuristics are well-tuned [10, 11].

This theoretical picture is consistent with the empirical record: as of early 2026, no quantum approach — whether quantum annealing, QAOA, or hybrid — has demonstrated a sustained, commercially relevant speedup over best-in-class classical methods for any real-world combinatorial optimisation problem [10, 11, 12]. The D-Wave quantum advantage claim of March 2025 (King et al., Science) pertains to quantum simulation of spin glass dynamics, not to combinatorial optimisation [39].

### 1.3 — Instance-Specific vs Worst-Case Quantum Advantage

The complexity-theoretic framework described in Section 1.2 governs worst-case behaviour — it says nothing about whether quantum methods can offer heuristic value on specific problem instances with favourable structural properties. This distinction is critical for practitioners evaluating quantum approaches.

**Quantum advantage is instance-specific, not problem-class-wide.** A February 2026 study by Muramatsu et al. introduced a gradient variance framework for predicting when quantum annealing outperforms classical methods [40]. The key finding is that quantum annealing shows measurable advantages when energy landscapes exhibit high gradient variance (σ > 0.3), indicating rugged landscapes with many local minima separated by tall, narrow barriers. In such landscapes, quantum tunnelling — the quantum mechanical phenomenon allowing a system to traverse energy barriers without classically "climbing" over them — provides a genuine physical mechanism for escaping local optima that trap classical thermal fluctuations [26, 29, 40].

**The D-Wave scaling advantage.** The most credible evidence for quantum advantage in approximate optimisation comes from Munoz-Bauza and Lidar (2025), published in Physical Review Letters [41]. Using D-Wave's Advantage processor with quantum annealing correction (QAC, creating ~1,300 error-suppressed logical qubits), the authors demonstrated that quantum annealing scales more favourably than parallel tempering with isoenergetic cluster moves (PT-ICM) — the best known classical heuristic — on a family of 2D spin-glass problems with high-precision interactions [41]. The advantage is in approximate optimisation (finding solutions within ≥1% of the optimal value), not in exact optimisation [41].

However, the generalisability of this finding is contested. Researchers at EPFL (Mauron and Carleo, 2025) demonstrated that time-dependent variational Monte Carlo can match or surpass D-Wave's quantum annealers on systems up to 128 spins using polynomial classical resources [42]. Researchers at the Flatiron Institute (Tindall et al., 2025) achieved lower errors than D-Wave on selected instances using belief propagation [43]. These classical counterattacks illustrate a recurring pattern: quantum demonstrations on specialised benchmarks are rapidly matched by classical algorithmic innovation.

**Structural conditions for heuristic value.** Quantum annealing is most promising for problems with high energy landscape ruggedness, dense quadratic coupling (where quantum-inspired and quantum hardware operates in its native regime), and time-bounded decision contexts where finding a good solution quickly matters more than proving optimality [10, 11, 40]. Problems with sparse QUBO matrices are in the wrong regime for Ising machines — this is a fundamental mismatch, not a tuning issue (Cross-cutting principle 1) [10, 11].

### 1.4 — Five Theoretical Barriers to Gate-Based Quantum Optimization

Gate-based quantum optimisation, primarily through QAOA, faces five well-characterised theoretical barriers that collectively explain why near-term quantum advantage for combinatorial optimisation remains elusive.

**Barrier 1: Barren plateaus.** As the number of qubits and circuit depth increase, the variational landscape of QAOA and other variational quantum algorithms becomes exponentially flat — cost function gradients vanish exponentially with system size [13, 14]. This phenomenon, established by McClean et al. (2018) and comprehensively reviewed by Larocca et al. in Nature Reviews Physics (2025), means that the classical optimiser steering quantum circuit parameters cannot distinguish between nearby parameter settings, stalling optimisation entirely [13, 14]. A January 2026 paper by Mao et al. (Tencent Quantum Laboratory) proved that QAOA-MaxCut suffers from barren plateaus for asymptotically all graphs: for Erdős-Rényi random graphs G(n, 1/2), the dynamical Lie algebra (DLA) dimension scales as Θ(4ⁿ) with probability at least 1 - exp(-Ω(n)), implying loss function variance of O(1/2ⁿ) [44]. Applied to over 3,500 MQLib benchmark instances, at least 75% had DLA dimension exceeding 2¹²⁸ [44].

The barren plateau problem is not merely an engineering obstacle. The Los Alamos team showed that the absence of barren plateaus is connected to the dequantisation of algorithms — when gradients are detectable, the algorithm may not perform better than classical counterparts [14]. This creates a fundamental dilemma: algorithms must be expressive enough to explore the relevant solution space but not so expressive that gradients vanish.

Some mitigation strategies exist. The Grover-mixer variant (GM-QAOA) provably avoids barren plateaus for a broad class of optimisation problems by maintaining a maximal set of conserved quantities in its dynamical Lie algebra [45]. Fixed-Parameter-Count QAOA (FPC-QAOA) decouples circuit depth from the number of trainable parameters [46]. However, neither approach has demonstrated practical quantum advantage at scale.

**Barrier 2: The Overlap Gap Property.** For certain random combinatorial optimisation problems (notably random k-SAT, random graph colouring, and some sparse random Max-Cut instances), the Overlap Gap Property (OGP) implies that near-optimal solutions are isolated from one another in Hamming distance — there are no paths through solution space that maintain near-optimal quality [15]. This has rigorous consequences: any stable algorithm, including QAOA at bounded depth, cannot find solutions above a threshold quality for OGP-exhibiting instances [15]. The OGP is a property of the problem instance, not the algorithm, and it affects quantum and classical local-search methods alike.

**Barrier 3: The noise–depth trade-off.** Current NISQ devices suffer from gate errors (typically 0.1–1% for two-qubit gates), limited coherence times, and cross-talk [16, 17]. These noise sources accumulate with circuit depth, effectively limiting practical QAOA to shallow circuits (p ≤ 5–10 layers) [16, 17]. Wang et al. (2021) demonstrated that noise itself can induce barren plateaus even in circuits that would otherwise have trainable gradients, compounding the problem described in Barrier 1 [16]. The fundamental trade-off is clear: deeper circuits are needed for better approximation ratios, but deeper circuits are more corrupted by noise. Fault-tolerant quantum error correction would resolve this, but current hardware is far from the required thresholds at useful scale (see Barrier 5).

**Barrier 4: Classical simulability at current scales.** Medvidović and Cirac (2021) demonstrated that neural network quantum states can classically simulate QAOA circuits up to 54 qubits at 4 layers without requiring large-scale computational resources [18]. This result directly challenges the prospects for near-term quantum advantage: if classical methods can efficiently reproduce the outputs of QAOA at the scales accessible to current hardware, no computational advantage exists regardless of quantum hardware improvements within that scale regime [18].

**Barrier 5: Absence of fault-tolerant hardware.** Genuine quantum advantage for optimisation likely requires fault-tolerant quantum computing with thousands of error-corrected logical qubits [19, 20]. Current roadmaps target the first useful fault-tolerant systems around 2029–2033: IBM targets 200 logical qubits by 2029 (Starling) [19], Quantinuum aims for universal fault tolerance by 2030, and IonQ projects 8,000 logical qubits by 2029 [10, 20]. Even when achieved, the overhead of quantum error correction may limit practical applicability to problems where quantum speedups are substantial enough to overcome the gate-speed disadvantage [10]. For combinatorial optimisation, where the best theoretical speedup is generally quadratic (Grover), the crossover point remains uncertain.

### 1.5 — The LP Relaxation Gap as Primary Predictor of MILP Difficulty

The tightness of the LP relaxation is the single most important practical determinant of whether a MILP instance is solvable quickly or will require prohibitive computation [2, 3, 21].

**The mechanism.** When integer constraints in a MILP are relaxed (allowing fractional values), the resulting LP relaxation is computationally easy and provides a bound on the optimal integer solution. The gap between this LP bound and the true integer optimum — the integrality gap — directly determines the efficiency of branch-and-bound [2, 3, 21, 24]. A tight relaxation (small gap) allows the solver to prune most of the search tree early, because LP bounds at each node are close to the integer optimum and many branches can be eliminated as suboptimal [2, 3, 21]. A weak relaxation (large gap) means the LP bound gives highly optimistic estimates, forcing the solver to explore an exponentially larger tree before it can prove optimality or near-optimality [2, 3, 21].

**Evidence and practical significance.** The significance of the LP relaxation gap is supported by decades of computational experience and is considered practitioner consensus in the MILP community [21, 22]. Experienced optimisation researchers converge on three primary MILP difficulty indicators: (1) the LP relaxation gap, (2) model symmetry, and (3) LP relaxation solve time [21, 22]. The form of the model typically has more impact than specific data instances — the same model solved weekly with different parameters tends to show consistent difficulty levels [22].

The effect is dramatically illustrated by problem-specific examples. Vehicle Routing Problems with Time Windows (VRPTW) can exhibit sensitivity cliffs: a 20-node instance may solve in 20 seconds while a structurally similar 19-node instance exceeds one hour, because minor structural changes destroy properties that made the LP relaxation tight. The Markowitz portfolio model with cardinality constraints transforms from a millisecond QP (without cardinality) to a multi-hour MIQP (with cardinality) because the binary cardinality variables produce an extremely weak LP relaxation.

**Strengthening weak relaxations.** The cutting plane paradigm directly addresses weak relaxations by adding valid inequalities that tighten the LP bound without removing integer-feasible points [3, 24]. The Goemans-Williamson SDP relaxation for Max-Cut, achieving a 0.878-approximation ratio, exemplifies how a stronger relaxation paradigm (SDP rather than LP) can dramatically improve solution quality [30]. Within MILP, Gomory cuts, cover inequalities, clique cuts, and flow cuts are applied dynamically during branch-and-cut to tighten bounds [3].

**Honest limitations.** The LP relaxation gap is not a universal difficulty predictor. Several additional factors matter significantly [21, 22]:

*Symmetry:* Problems with many equivalent solutions (e.g., identical machines in scheduling) cause the solver to explore redundant branches, even when the LP relaxation is reasonably tight [22]. Symmetry-breaking constraints or orbital fixing can mitigate this.

*Constraint density and coefficient structure:* Coefficient correlation in knapsack problems significantly increases solving difficulty independently of the integrality gap [22]. The number of non-zero coefficients is a good predictor of LP relaxation solve time [22].

*Problem decomposability:* Problems with block-diagonal structure can be solved efficiently via decomposition (Dantzig-Wolfe, Benders) even when the monolithic LP relaxation is weak [32].

*Nonlinearity:* For mixed-integer nonlinear programs, the LP relaxation concept generalises to convex relaxations, but the gap between the convex relaxation and the global optimum is often much larger and harder to close.

The LP relaxation gap is best understood as a necessary but not sufficient condition for tractability: a tight gap virtually guarantees efficient solving, but a loose gap does not guarantee intractability if other structural properties (decomposability, limited symmetry) are favourable [21, 22].

### 1.6 — Pre-Estimating Tractability: The Five-Minute Test

Before committing to implementation, practitioners benefit from a rapid assessment of whether a problem instance is likely to be tractable. The following heuristic indicators — collectively forming a "Five-Minute Test" — synthesise the difficulty factors discussed in preceding sections.

**Indicator 1: Problem class recognition.** Some problem classes have known complexity signatures. Network flows, shortest paths, and assignment problems are polynomial-time solvable via TU structure. Standard MILP with tight formulations (set covering, facility location with well-designed cuts) is typically tractable at industrial scale [2, 3]. Quadratic assignment, vehicle routing with many constraints, and job-shop scheduling with hundreds of jobs are notoriously difficult and may require metaheuristics or decomposition.

**Indicator 2: LP relaxation quality estimate.** Solve the LP relaxation and compare the bound to a feasible integer solution (found by a simple heuristic). If the gap is < 5%, the problem is likely tractable with modern MILP solvers. If > 20%, expect difficulty and plan for cutting planes, decomposition, or heuristic approaches [2, 3, 21].

**Indicator 3: Variable and constraint count.** As a rough guide: continuous LP with millions of variables is routine; MILP with up to ~100,000 binary variables and tight LP relaxation is typically tractable; MILP with > 1,000,000 binary variables requires decomposition or heuristics; dense QUBO with > 10,000 variables is beyond native quantum annealing but within quantum-inspired hardware capability [10, 11, 12].

**Indicator 4: Symmetry assessment.** Check whether the problem has many interchangeable entities (identical machines, identical vehicles, interchangeable time slots). If so, expect symmetry-induced difficulty even with tight LP relaxations, and plan for symmetry-breaking techniques [22].

**Indicator 5: Constraint structure.** Are constraints predominantly linear equalities/inequalities (favours MILP), logical/combinatorial (favours CP), or are they dominated by "all-different" or sequencing constraints (strongly favours CP-SAT)? The choice of paradigm is often more impactful than the choice of solver within a paradigm [4, 5].

**Complexity rules of thumb by problem type.** The following table provides order-of-magnitude guidance — it is the author's consolidation of practitioner experience and should not be treated as rigorous complexity bounds.

| Problem type | Typical tractable scale | Key difficulty driver | Recommended starting paradigm |
|---|---|---|---|
| LP / Network flow | Millions of variables | Constraint density | LP / Network simplex [1, 2] |
| Set covering / partitioning | 100,000+ binaries | Column count | MILP + column generation |
| Facility location | 10,000+ binaries | LP gap (usually tight) | MILP [2, 3] |
| Vehicle routing (CVRP) | 200–500 customers | LP gap (weak), subtour elimination | MILP + LNS or CP-SAT [4, 5] |
| Job-shop scheduling | 50–100 jobs × 10 machines | Disjunctive constraints | CP-SAT or MILP + LNS [4, 5] |
| Portfolio (cardinality) | 500 assets | Weak MIQP relaxation | MIQP + heuristics |
| Dense QUBO | 100,000+ variables | Energy landscape ruggedness | Quantum-inspired hardware [10, 11] |
| Sparse QUBO | 10,000+ variables | Wrong regime for Ising machines | MILP (avoid QUBO encoding) [10, 11] |

*Author's assessment:* The table above represents a synthesis of evidence from the referenced literature and practical experience. Scale thresholds are approximate and solver-dependent; they reflect typical performance of leading solvers (Gurobi 11/12, CPLEX 22.1, CP-SAT) as of early 2026.

---

## Reference List

[1] Dantzig, G. B. "Maximization of a linear function of variables subject to linear inequalities." In: Koopmans, T. C. (ed.), Activity Analysis of Production and Allocation, Wiley, pp. 339–347, 1951 (work from 1947). https://dl.acm.org/doi/pdf/10.1145/87252.88081

[2] Bixby, R. E. "A brief history of linear and mixed-integer programming computation." Documenta Mathematica, Extra Volume ISMP, 107–121, 2012. https://www.math.uni-bielefeld.de/documenta/vol-ismp/25_bixby-robert.pdf

[3] Wolsey, L. A. et al. "Last fifty years of integer linear programming: A focus on recent practical advances." European Journal of Operational Research, 2024. https://www.sciencedirect.com/science/article/pii/S0377221724008877

[4] Krupke, D. "The CP-SAT Primer." 2024. https://d-krupke.github.io/cpsat-primer

[5] Ohrimenko, O., Stuckey, P. J. & Codish, M. "Propagation via lazy clause generation." Constraints, 14(3), 357–391, 2009. https://link.springer.com/article/10.1007/s10601-008-9064-x

[6] MiniZinc Challenge Results, 2018–2025. https://www.minizinc.org/challenge.html

[7] Wikipedia. "Quantum complexity theory." Last updated January 2026. https://en.wikipedia.org/wiki/Quantum_complexity_theory

[8] Watrous, J. "Quantum Computational Complexity." arXiv:0804.3401, 2008. https://arxiv.org/abs/0804.3401

[9] Bennett, C. H., Bernstein, E., Brassard, G. & Vazirani, U. "Strengths and weaknesses of quantum computing." SIAM Journal on Computing, 26(5), 1510–1523, 1997. https://epubs.siam.org/doi/10.1137/S0097539796300933

[10] Quinton, F. A. et al. "Quantum annealing applications, challenges and limitations for optimisation problems compared to classical solvers." Scientific Reports, 15, 96220, 2025. https://www.nature.com/articles/s41598-025-96220-2

[11] Blekos, K. et al. "A review on Quantum Approximate Optimization Algorithm and its variants." Physics Reports, 1068, 1–127, 2024. https://www.sciencedirect.com/science/article/pii/S0370157323003739

[12] Krol, A. et al. "An optimization case study for solving a transport robot scheduling problem on quantum-hybrid and quantum-inspired hardware." Scientific Reports, 13, 18310, 2023. https://www.nature.com/articles/s41598-023-45368-2

[13] Larocca, M. et al. "Barren plateaus in variational quantum computing." Nature Reviews Physics, 2025. DOI: 10.1038/s42254-025-00813-9. https://arxiv.org/abs/2405.00781

[14] Phys.org. "Understanding quantum computing's most troubling problem—the barren plateau." June 12, 2025. https://phys.org/news/2025-06-quantum-problem-barren-plateau.html

[15] Gamarnik, D. "The Overlap Gap Property: A Topological Barrier to Optimizing over Random Structures." Proceedings of the National Academy of Sciences, 118(41), 2021. https://arxiv.org/abs/2108.06049

[16] Wang, S. et al. "Noise-induced barren plateaus in variational quantum algorithms." Nature Communications, 12, 6961, 2021. https://www.nature.com/articles/s41467-021-27045-6

[17] Harrigan, M. P. et al. "Quantum approximate optimization of non-planar graph problems on a planar superconducting processor." Nature Physics, 17, 332–336, 2021. https://www.nature.com/articles/s41567-020-01105-y

[18] Medvidović, M. & Cirac, J. I. "Classical variational simulation of the Quantum Approximate Optimization Algorithm." npj Quantum Information, 7, article 101, 2021. https://www.nature.com/articles/s41534-021-00440-z

[19] IBM Quantum. "Scaling for quantum advantage and beyond." IBM Quantum Blog, Quantum Developer Conference, 2025. https://www.ibm.com/quantum/blog

[20] Quantum Computing Report. "Recap: D-Wave Qubits 2025 Conference." April 6, 2025. https://quantumcomputingreport.com/recap-d-wave-qubits-2025-conference/

[21] Gurobi Optimization. "Mixed-Integer Programming (MIP/MILP) – A Primer on the Basics." 2026. https://www.gurobi.com/resources/mixed-integer-programming-mip-a-primer-on-the-basics/

[22] Hill, R. R. & Reilly, C. H. "The effects of coefficient correlation structure in two-dimensional knapsack problems on solution procedure performance." Management Science, 46(2), 302–317, 2000. https://pubsonline.informs.org/doi/10.1287/mnsc.46.2.302.11930. See also: ResearchGate discussion "How to measure the difficulty of a MILP problem?" https://www.researchgate.net/post/How_to_measure_the_difficulty_of_a_Mixed-Linear_Integer_Programming_MILP_problem

[23] Williamson, D. P. & Shmoys, D. B. "The Design of Approximation Algorithms." Cambridge University Press, 2011. https://www.designofapproxalgs.com/

[24] Wikipedia. "Linear programming relaxation." Last updated December 2025. https://en.wikipedia.org/wiki/Linear_programming_relaxation

[25] Lucas, A. "Ising formulations of many NP problems." Frontiers in Physics, 2, article 5, 2014. https://www.frontiersin.org/articles/10.3389/fphy.2014.00005/full

[26] Kadowaki, T. & Nishimori, H. "Quantum annealing in the transverse Ising model." Physical Review E, 58, 5355, 1998. https://journals.aps.org/pre/abstract/10.1103/PhysRevE.58.5355

[27] Ohrimenko, O., Stuckey, P. J. & Codish, M. "Propagation via lazy clause generation." Constraints, 14(3), 357–391, 2009. https://link.springer.com/article/10.1007/s10601-008-9064-x

[28] Farhi, E., Goldstone, J. & Gutmann, S. "A Quantum Approximate Optimization Algorithm." arXiv:1411.4028, 2014. https://arxiv.org/abs/1411.4028

[29] Albash, T. & Lidar, D. A. "Adiabatic quantum computation." Reviews of Modern Physics, 90, 015002, 2018. https://journals.aps.org/rmp/abstract/10.1103/RevModPhys.90.015002

[30] Goemans, M. X. & Williamson, D. P. "Improved approximation algorithms for maximum cut and satisfiability problems using semidefinite programming." Journal of the ACM, 42(6), 1115–1145, 1995. https://dl.acm.org/doi/10.1145/227683.227684

[31] SolverMax Blog. "Solver performance: 1989 vs 2024." 2024. https://solvermax.com/blog/solver-performance-1989-vs-2024

[32] Hooker, J. N. & Ottosson, G. "Logic-based Benders decomposition." Mathematical Programming, 96(1), 33–60, 2003. https://link.springer.com/article/10.1007/s10107-003-0375-9

[33] D-Wave Press Release. "D-Wave Introduces New Hybrid Quantum Solver at Qubits 2024." September 2024. https://www.dwavequantum.com/company/newsroom/press-release/

[34] D-Wave Documentation. "Leap Service's Hybrid Solvers." https://docs.dwavequantum.com/en/latest/industrial_optimization/leap_hybrid.html

[35] Quantagonia. "Solving QUBOs to Proven Optimality." Technical blog series, 2022–2025. https://www.quantagonia.com/blog

[36] Cenikj, G. et al. "Landscape features in single-objective continuous optimization: Have we hit a wall in algorithm selection generalization?" Swarm and Evolutionary Computation, 2025. https://www.sciencedirect.com/journal/swarm-and-evolutionary-computation

[37] Kerschke, P. et al. "Automated Algorithm Selection: Survey and Perspectives." Evolutionary Computation, 27(1), 3–45, 2019. MIT Press. https://direct.mit.edu/evco/article/27/1/3/1083/Automated-Algorithm-Selection-Survey-and

[38] Raz, R. & Tal, A. "Oracle Separation of BQP and PH." Proceedings of the 51st Annual ACM SIGACT Symposium on Theory of Computing, 2019. https://arxiv.org/abs/1820.00457

[39] King, A. D. et al. "Beyond-classical computation in quantum simulation." Science, 388, 199–204, 2025. https://www.science.org/doi/10.1126/science.ado6285

[40] Muramatsu, S. et al. "When Does Quantum Annealing Outperform Classical Methods? A Gradient Variance Framework." arXiv:2602.16875, February 2026. https://arxiv.org/abs/2602.16875

[41] Munoz-Bauza, H. & Lidar, D. A. "Scaling Advantage in Approximate Optimization with Quantum Annealing." Physical Review Letters, 2025. https://arxiv.org/abs/2401.07184

[42] Mauron, L. & Carleo, G. "Time-dependent variational Monte Carlo simulation of quantum annealing in spin glass models." arXiv:2503.08247, 2025. https://arxiv.org/abs/2503.08247

[43] Tindall, J. et al. "Classical approach demonstrably outperforms quantum annealing on spin glass problems." arXiv:2503.05693, 2025. https://arxiv.org/abs/2503.05693

[44] Mao, R. et al. "QAOA-MaxCut has barren plateaus for almost all graphs." arXiv:2512.24577, January 2026. https://arxiv.org/abs/2512.24577

[45] Tsvelikhovskiy, B. et al. "Provable avoidance of barren plateaus for the Quantum Approximate Optimization Algorithm." arXiv:2509.10424, 2025. https://arxiv.org/abs/2509.10424

[46] Gonciulea, A. et al. "Fixed-Parameter-Count QAOA." arXiv:2512.21181, 2025. https://arxiv.org/abs/2512.21181

---

*End of Part 1 — Mathematical Foundations & Complexity Theory*
*Total scope: 6 questions answered (1.1–1.6), addressing the theoretical underpinnings and limits governing all subsequent Parts.*