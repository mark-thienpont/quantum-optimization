# Part 2 — Problem Formulation & Encoding

**Quantum & Classical Combinatorial Optimization — Integrated Report Series**

**Author:** Mark Thienpont
**Date:** March 2026
**Scope:** How to translate real-world problems into forms solvers can process, and what is gained or lost in translation.

---

## Table of Contents

1. Executive Summary
2. Terminology List
3. Main Text
   - 2.1 — Why QUBO Is the Standard Formulation for Quantum Optimization Hardware
   - 2.2 — Structural Information Destroyed During QUBO Encoding
   - 2.3 — Alternative Formulations That Preserve More Structure
   - 2.4 — Structured Variable Types: The Set/List Encoding Shift
   - 2.5 — Hypergraph-Based Approaches for Higher-Order Interactions
   - 2.6 — Practical Quadratization Techniques
   - 2.7 — The Formulation–Decomposition Trade-Off
   - 2.8 — Why QUBO as a Universal Interchange Format Is Limiting
4. Reference List

---

## Executive Summary

This report examines the central encoding question in quantum optimisation: how real-world problems are translated into forms that solvers — classical, quantum, and quantum-inspired — can process, and what structural information is preserved or destroyed during that translation. The analysis covers eight questions spanning the QUBO paradigm, its alternatives, and the strategic trade-offs governing formulation choices.

QUBO became the standard formulation for quantum optimisation hardware because it sits at the intersection of three physical constraints: qubits are binary variables, two-body couplings are the native hardware interaction order, and ground-state search is the native computational operation [1, 2, 3]. This triple alignment is historically contingent — rooted in the development of quantum annealing hardware — but is not theoretically inevitable [4, 5].

The cost of standardising on QUBO is substantial and measurable. QUBO encoding systematically destroys four categories of exploitable structure: constraint hierarchies are flattened into penalty terms, non-binary variables require inflating binary expansions, problem symmetries become opaque in the flat Q-matrix, and natural decomposition boundaries are obscured [4, 5, 6, 7]. Benchmarking evidence confirms that classical MIP solvers exploiting native structure consistently outperform QUBO-based solvers on the same problems, with the encoding overhead identified as a primary driver [6, 8, 9]. This is not a tuning issue — it is a fundamental structural disadvantage (Cross-cutting principle 2).

A rich landscape of alternatives is emerging. Constraint-preserving QAOA variants (XY-mixer, FlexQAOA, FALQON-C, Choco-Q) enforce feasibility through circuit architecture rather than penalty terms [10, 11, 12, 13]. PUBO/HUBO formulations preserve higher-order interactions, achieving up to an order of magnitude qubit savings and larger minimum energy gaps [14, 15]. Grover Adaptive Search with constrained polynomial binary optimisation (CPBO) provides a provable quadratic speedup while preserving full constraint structure [16, 17]. Program-based QAOA (Prog-QAOA) compiles problem programs directly to quantum circuits, bypassing the QUBO intermediate representation entirely [18]. These alternatives share a common principle: the circuit-based quantum computing model is strategically better positioned for structure-preserving optimisation than quantum annealing, precisely because gate-based circuits can implement arbitrary unitaries [4].

The most significant modelling development in quantum-related optimisation over the past two years is the convergence on structured combinatorial variable types — list variables, set variables, and disjoint-list collections — by both D-Wave's Stride solver and Hexaly [19, 20, 21]. These variable types eliminate the n² binary-variable explosion that cripples both MILP and standard QUBO on routing, scheduling, and assignment problems, and they represent the most promising near-term path to practical quantum/quantum-inspired advantage (Cross-cutting principle 5).

However, a central asymmetry governs the field: advanced formulations that preserve structure lack the decomposition infrastructure needed for production-scale deployment, while QUBO — despite its structural limitations — benefits from a mature ecosystem of decomposition methods (Cross-cutting principle 7). Resolving this formulation–decomposition trade-off is the field's most important open problem (see Part 7 for the full scale-out analysis).

---

## Terminology List

| Term | Definition |
|------|-----------|
| **Adiabatic theorem** | Foundational result in quantum mechanics stating that a system remains in its instantaneous ground state if the Hamiltonian changes sufficiently slowly; underpins quantum annealing [1, 3]. |
| **Choco-Q** | Commute Hamiltonian QAOA framework handling arbitrary linear constraints through a commuting driver Hamiltonian, broader than XY-mixer approaches [13]. |
| **Constraint flattening** | The process of converting hard constraints (equalities, inequalities, implications) into quadratic penalty terms during QUBO encoding, destroying constraint hierarchy [4, 5]. |
| **CPBO (Constrained Polynomial Binary Optimisation)** | Minimisation of a polynomial objective over binary variables subject to polynomial constraints, without penalty-based encoding [16, 17]. |
| **DAG (Directed Acyclic Graph)** | In the context of D-Wave's Stride solver, the computational graph representation where every variable, constant, and operation is a node with directed edges encoding data flow [22]. |
| **Disjoint-list collection** | A partition of n elements into m ordered sequences; used to represent multi-vehicle routing as m route variables, each an ordered list of customers [19, 20, 21]. |
| **Domain-wall encoding** | An alternative binary encoding where an integer value k is represented by k ones followed by zeros; can outperform standard one-hot encoding on quantum hardware [23]. |
| **FALQON-C** | Feedback-based Algorithm for Quantum Optimisation with Constraints; uses Lyapunov control theory to guide quantum evolution without classical optimisation loops [24]. |
| **FlexQAOA** | A practical QAOA implementation handling one-hot constraints via XY ring mixers and inequality constraints natively within the circuit structure [12]. |
| **Gauged local quantum annealing** | A technique mapping HUBO problems to Z₂ lattice gauge theory on a dual graph, achieving order-of-magnitude speedups via gauge symmetry exploitation [25]. |
| **Grover Adaptive Search (GAS)** | An iterative quantum algorithm using Grover amplitude amplification to find progressively better solutions; provides provable quadratic speedup [16, 17]. |
| **HUBO/PUBO** | Higher-Order / Polynomial Unconstrained Binary Optimisation; extends QUBO to polynomial terms of degree ≥ 3, avoiding auxiliary variable overhead from quadratisation [14, 15, 26]. |
| **HypOp** | A framework using hypergraph neural networks for solving higher-order constrained combinatorial optimisation problems with arbitrary cost functions [27]. |
| **Hypergraph** | A generalisation of a graph where edges (hyperedges) can connect three or more nodes; the natural representation for higher-order interaction terms in PUBO [27, 28]. |
| **IF-QAOA (Integer-Feasible QAOA)** | A QAOA variant generating integer-feasible solutions through problem-specific circuit architecture [12]. |
| **Ising model** | A physics model of interacting binary spins (σ ∈ {-1, +1}) with Hamiltonian H = Σ Jᵢⱼσᵢσⱼ + Σ hᵢσᵢ; mathematically equivalent to QUBO via variable substitution [1, 2, 3]. |
| **List variable** | An ordered permutation of n elements; used in D-Wave Stride and Hexaly to represent sequencing decisions where every permutation is feasible by construction [19, 20, 21]. |
| **Minor embedding** | The process of mapping logical problem variables onto chains of physical qubits to achieve required connectivity on sparse quantum hardware topologies [2, 5]. |
| **Motzkin-Straus theorem** | A result connecting the maximum clique problem to continuous quadratic optimisation; its hypergraph extensions enable formulations preserving higher-order interactions [28]. |
| **One-hot encoding** | A binary encoding where an integer variable with k values is represented by k binary variables, exactly one of which equals 1; standard in QUBO but inflates variable count [2, 5]. |
| **Parity Architecture** | A hardware-software co-design (Lechner-Hauke-Zoller) allowing arbitrary-order interactions with only local connectivity, bypassing QUBO decomposition [23]. |
| **Penalty term** | A term λ·g(x)² added to the QUBO objective to encode a constraint g(x) = 0; requires careful tuning of the coefficient λ [2, 5, 6]. |
| **Prog-QAOA** | Program-based QAOA; compiles classical programs computing objective functions and constraint checks directly into quantum circuits, bypassing the QUBO intermediate [18]. |
| **Quadratisation** | Introduction of auxiliary binary variables to reduce higher-order polynomial terms to quadratic form for QUBO compatibility [14, 26, 29]. |
| **QUBO (Quadratic Unconstrained Binary Optimisation)** | Minimisation of xᵀQx over binary variables x ∈ {0,1}ⁿ; the native input format for quantum annealers and quantum-inspired hardware [1, 2, 3]. |
| **R-QAOA (Recursive QAOA)** | A variant that recursively eliminates variables based on observed correlations, reducing problem size until it fits on available hardware [30]. |
| **Rosenberg reduction** | The classical technique (1975) for replacing a product xᵢxⱼ with an auxiliary variable y and penalty terms to enforce y = xᵢxⱼ, enabling quadratisation [26, 29]. |
| **Set variable** | An unordered subset from a universe; used in Stride and Hexaly for bin-packing and selection problems where membership constraints are implicit [19, 20, 21]. |
| **Structured variable types** | List, set, and disjoint-list variables that carry implicit constraints through their combinatorial structure, eliminating the need for explicit binary encoding [19, 20, 21]. |
| **Two-Step QAOA** | A variant explicitly separating constraint satisfaction from cost optimisation, enabling cleaner decomposition [30]. |
| **Variable inflation** | The increase in problem size caused by encoding non-binary variables (integer, continuous, categorical) as binary vectors in QUBO [4, 5, 6]. |
| **XY-mixer** | A constraint-preserving mixer Hamiltonian based on Heisenberg XY interactions that preserves Hamming weight, applicable to "select exactly k from n" problems [10, 11]. |

---

## Main Text

### 2.1 — Why QUBO Is the Standard Formulation for Quantum Optimization Hardware

QUBO dominance in quantum optimisation rests on a triple alignment between the mathematical formulation and the physical operations of quantum hardware [1, 2, 3].

**Qubits are binary variables.** The fundamental computational unit of a quantum computer is the qubit, which upon measurement collapses to one of exactly two states: |0⟩ or |1⟩. A problem expressed over binary decision variables x_i ∈ {0,1} maps one-to-one onto qubit states, with each measurement directly yielding the variable's value [1, 2]. Any problem involving integer, categorical, or continuous variables must first be encoded into binary form, introducing overhead that is absent for naturally binary problems.

**Two-body interactions are the native coupling.** In quantum annealing hardware, qubits are physically coupled through programmable pairwise interactions. The problem Hamiltonian takes the Ising form H = Σ hᵢσᵢ + Σ Jᵢⱼσᵢσⱼ, containing only single-spin and two-spin interaction terms [1, 2, 3]. Higher-order interactions (three-body and above) are not physically available and must be decomposed into pairwise interactions using auxiliary variables [1, 14]. In gate-based quantum computers, the native two-qubit gates (CNOT, CZ) similarly implement pairwise interactions; higher-order interactions can be synthesised through gate sequences but at increased circuit depth and noise accumulation [1, 4].

**Ground-state search is the native operation.** Quantum annealing evolves a system from an easily prepared initial state toward the ground state of a problem Hamiltonian; the physics naturally seeks the lowest-energy configuration [1, 3]. QUBO provides exactly this: a cost function f(x) = xᵀQx interpretable as the energy of an Ising spin system, where minimising f(x) is equivalent to finding the ground state [1, 2]. The conversion between QUBO and Ising form is the linear substitution σᵢ = 2xᵢ - 1 [1, 2].

**The Ising equivalence and NP-hard universality.** The mathematical equivalence between QUBO and the Ising model — a foundational model in statistical physics studied for over a century — connects quantum optimisation to an enormous body of physics literature on phase transitions, spin glasses, and statistical mechanics [1, 2]. Furthermore, QUBO is NP-hard, meaning any problem in NP can be reduced to a QUBO instance in polynomial time [1, 2, 31]. Lucas (2014) provided Ising Hamiltonian formulations for all 21 of Karp's classic NP-complete problems, demonstrating polynomial qubit scaling in every case [31]. This universality is why QUBO became the lingua franca of quantum optimisation.

**The intellectual lineage.** QUBO's dominance did not emerge from a single paper. Kadowaki and Nishimori (1998) introduced quantum annealing for Ising Hamiltonians [3]. Farhi et al. (2000/2001) formalised Adiabatic Quantum Computing with Ising/QUBO as the central object [32]. D-Wave's 2011 demonstration of a programmable 128-qubit quantum annealer made the Ising/QUBO formulation a practical necessity [33]. Lucas (2014) provided the compendium connecting combinatorial problems to Ising form [31]. Farhi, Goldstone, and Gutmann (2014) extended the QUBO paradigm to gate-based hardware through QAOA [34]. Glover, Kochenberger, and Du (2018) bridged the gap to the optimisation community with practical QUBO formulation techniques [35].

However, QUBO's dominance is historically contingent, not theoretically inevitable. It reflects the development path of quantum annealing hardware, not an intrinsic property of quantum computation [4, 5]. The gate-based quantum computing model can operate on far richer formulations, a point developed in Sections 2.3 and 2.7.

### 2.2 — Structural Information Destroyed During QUBO Encoding

The act of converting a structured combinatorial optimisation problem into QUBO form incurs substantial and measurable costs across four categories of information loss [4, 5, 6, 7].

**Constraint flattening.** Hard constraints — equalities, inequalities, logical implications — are converted to quadratic penalty terms with Lagrangian multipliers λ [4, 5, 6]. The hierarchical structure of constraints (which are most important, which are interdependent, which define feasibility versus optimality) is collapsed into a single scalar-weighted sum. D-Wave acknowledges that the penalty settings may not be optimal for all problems [5, 22]. Furthermore, the penalty approach means that infeasible solutions populate the search space, often outnumbering feasible solutions by orders of magnitude [4, 10]. The tuning of penalty parameters is problem-specific and often requires empirical experimentation — a significant practical burden [4, 5, 6].

**Variable inflation.** Non-binary variables (integer, continuous, categorical) must be encoded as binary vectors through one-hot, binary, or unary encoding [4, 5]. An integer variable with domain [0, K] requires O(log K) to O(K) qubits depending on the encoding [5]. For vehicle routing with 50 customers and 5 vehicles, hundreds or thousands of binary variables are needed just to represent the basic decision structure, before encoding constraints [4, 5]. Nagies et al. (2025) demonstrated for 3-SAT that QUBO formulations require up to an order of magnitude more qubits than direct PUBO representations [14].

**Symmetry obscuration.** Many combinatorial problems have exploitable symmetries: permutation symmetry in assignment problems, rotational symmetry in scheduling, graph automorphisms in network optimisation [4, 5]. Classical solvers routinely exploit these symmetries to prune search spaces by orders of magnitude. In the flat QUBO matrix, these symmetries become computationally invisible to the solver — present in principle but practically inaccessible [4, 5].

**Decomposition loss.** Many large problems have natural decomposition structures: block-diagonal subproblems, tree-width bounds, geographic or temporal separability [4, 5]. Classical techniques like Benders decomposition, column generation, and branch-and-price exploit these structures directly. QUBO encoding creates a dense, monolithic matrix that obscures these decomposition opportunities [4, 5].

**Quantitative evidence.** The transport robot scheduling study by Krol et al. (2023) directly demonstrated that Gurobi, using a native MIP formulation, consistently outperformed both the Fujitsu Digital Annealer and D-Wave's hybrid solver operating on QUBO formulations of the same problem [8]. Müller et al. (2025) found that problems with linear or logarithmic QUBO "bloating" were systematically harder for QUBO-based solvers [9]. Fuchs et al. (2022) noted explicitly that penalty-based constraint enforcement is "harmful" because it often requires all-to-all connectivity, dramatically increasing QUBO matrix density and embedding overhead [10].

The performance degradation from QUBO encoding is not hypothetical — it is the documented primary reason why classical MIP solvers maintain their competitive advantage despite quantum hardware improvements (Cross-cutting principle 2).

### 2.3 — Alternative Formulations That Preserve More Structure

Six principal research directions address the QUBO bottleneck, each preserving different aspects of problem structure with different hardware requirements and maturity levels [4, 5].

**Constraint-preserving QAOA with XY-mixers.** The Quantum Alternating Operator Ansatz framework (Hadfield et al., 2019) generalises the original QAOA by replacing the standard transverse-field mixer with custom mixer Hamiltonians that restrict quantum evolution to the feasible subspace [10, 11]. If the initial state is feasible and the mixer only generates feasible-to-feasible transitions, every measurement outcome is guaranteed feasible. The XY-mixer, based on Heisenberg XY interactions, preserves Hamming weight, making it directly applicable to "select exactly k from n" problems: portfolio optimisation with fixed asset count, assignment problems, scheduling with fixed slots, and k-colouring [10, 11]. Wang et al. (2020) demonstrated that XY-mixers eliminate the sensitivity to penalty strength that plagues QUBO-based QAOA [11]. Shaydulin et al. (2023) demonstrated XY-mixer QAOA on Quantinuum's 32-qubit trapped-ion processor for portfolio optimisation [36]. Mixer-phaser ansätze (QAMPA, Larocca and Venturelli) achieve comparable performance at less than half the circuit depth of standard QAOA [37]. *Hardware readiness: NISQ-ready; demonstrated on up to 32 qubits on real hardware.*

**FlexQAOA.** Developed by Aqarios, FlexQAOA handles both one-hot constraints (via XY ring mixers) and inequality constraints (capacity limits, time windows) natively within the QAOA circuit structure [12]. By operating only within the feasible subspace, it avoids the exponential blow-up of infeasible states that plagues QUBO formulations [12]. Hess et al. (2025) proposed an efficient multi-constraint architecture unifying inequality and one-hot constraints with XY-mixers and IF-QAOA [12]. *Hardware readiness: Near-term NISQ; simulation-validated at moderate scale.*

**FALQON-C and feedback-based algorithms.** FALQON-C uses Lyapunov control theory to guide quantum evolution without classical parameter optimisation loops, potentially avoiding barren plateau issues [24]. The FALQON-IC variant (2025) extends to handling invalid configuration constraints [24]. *Hardware readiness: Early research; avoids classical optimiser bottleneck but requires moderate circuit depth.*

**Choco-Q.** Xiang et al. (2025, IEEE HPCA) introduced Choco-Q, embedding a commute Hamiltonian as the driver Hamiltonian to handle arbitrary linear constraints — substantially broader than XY-mixer one-hot constraints [13]. This approaches universal constraint-aware quantum optimisation for the diverse constraint types found in real-world problems (time windows, capacity limits, precedence, resource availability) [13]. *Hardware readiness: Research prototype; broader constraint handling than alternatives.*

**CPBO with Grover Adaptive Search.** Gilliam, Woerner, and Gonciulea (2021, JPMorgan Chase / IBM Research) developed GAS for constrained polynomial binary optimisation, providing a provable quadratic speedup while preserving full constraint structure as explicit quantum circuit logic [16, 17]. The oracle evaluates both objective function and constraint satisfaction conditions in superposition, flagging states that are both feasible and improving [16, 17]. Recent improvements include QAOA-assisted threshold selection and spin-variable reformulations reducing gate complexity [17]. *Hardware readiness: Requires fault-tolerant hardware (2029–2033); strongest long-term candidate.*

**Native circuit formulations (Prog-QAOA).** Published in Quantum (2025), Prog-QAOA compiles classical programs computing objective functions and constraint checks directly into quantum circuits, bypassing the QUBO intermediate entirely [18]. For TSP and Max-K-Cut, it produced circuits near-optimal in qubit count, gate count, and circuit depth simultaneously [18]. This represents the conceptual shift from "find the ground state of a physics Hamiltonian" to "evaluate this program on a superposition of inputs" [4, 18]. *Hardware readiness: Research-validated; most resource-efficient formulation for tested problems.*

The strategic conclusion is that the circuit-based quantum computing model is fundamentally better positioned for structure-preserving optimisation than quantum annealing, because gate-based circuits can implement arbitrary unitary operations — including constraint-preserving mixers, multi-qubit interactions, and problem-specific oracles — while quantum annealing is restricted to pairwise Ising interactions [4, 5].

### 2.4 — Structured Variable Types: The Set/List Encoding Shift

The most significant modelling development in quantum-related optimisation over the past two years is not a hardware breakthrough — it is a paradigm shift in how combinatorial decisions are represented [19, 20, 21].

**The encoding overhead problem.** Consider a 1,000-city, 50-vehicle Capacitated Vehicle Routing Problem (CVRP). Standard MILP requires n²m = 50 million binary assignment variables plus subtour elimination constraints — either O(n²) weak Miller-Tucker-Zemlin (MTZ) constraints or exponentially many Dantzig-Fulkerson-Johnson (DFJ) cuts requiring lazy generation [19, 20]. The LP relaxation is extremely weak (often 30–50% below the integer optimum), providing almost no pruning power [19, 20]. Standard QUBO encoding suffers identically: n² binary variables per vehicle with O(n²) penalty terms, yielding effective D-Wave problem sizes of 8–15 cities for native processing [19, 20].

**The structured variable solution.** Both D-Wave's Stride solver and Hexaly have independently converged on the same insight: replacing flat binary/integer decision variables with structured combinatorial variable types fundamentally changes which problems can be solved at industrial scale [19, 20, 21, 22].

*List variable:* An ordered permutation of n elements. For TSP, a single list variable of length n means the solver explores n! permutations rather than 2^(n²) binary combinations. Subtour elimination is implicit: every permutation is a valid tour by construction [19, 20, 22].

*Set variable:* An unordered subset from a universe. In bin packing, each bin has a set variable representing assigned items. Capacity constraints become direct sums, not Big-M linearisations [19, 20].

*Disjoint-list collection:* A partition of n elements into m ordered sequences. For CVRP: m vehicles each have a route (ordered customer list), every customer appears exactly once. The 50-million-binary MILP becomes 50 list variables totalling 1,000 elements [19, 20].

**The n² explosion disappears.** The variable-count reduction is dramatic and structural, not merely notational. A TSP with N cities requires O(N²) binary variables in standard MILP/QUBO but only a single list variable of size N with Stride or Hexaly [19, 20, 22]. The search space changes from 2^(N²) (binary assignments) to N! (permutations), and — critically — every state in the search space is feasible by construction. There are no penalty terms, no infeasible solutions to navigate around, and no constraint-tuning sensitivity [19, 20, 22].

**Three mechanisms of quantum/quantum-inspired uplift.** The combination of structured variables with quantum or quantum-inspired search enables three distinct advantage mechanisms [19]:

*Mechanism 1 — Quantum tunnelling through permutation barriers.* In list-variable search, the energy landscape over permutation space exhibits tall, thin barriers separating good basins of attraction. Quantum annealing can tunnel through these barriers directly. D-Wave's March 2025 quantum supremacy demonstration specifically showed this on a permutation-like structure [19, 38].

*Mechanism 2 — Massively parallel structured-space sampling.* Quantum-inspired platforms (SQBM+, Fujitsu DA, Fixstars) implement highly parallelised search using GPUs or custom ASICs. When combinatorial structure is encoded via set/list variables and translated to efficient QUBO subproblems only for quadratic interaction terms, the quantum-inspired solver evaluates millions of candidate permutation moves per second [19].

*Mechanism 3 — Nonlinear and surrogate-model objectives.* D-Wave Stride accepts arbitrary nonlinear objectives over list/set variables — products of three+ variables, min/max, logical OR — without linearisation. Since January 2026, ML surrogate models can be embedded directly into the optimisation objective [19, 22]. No MILP solver can handle this natively.

**Where structured variables fail.** The pattern does not help when the problem has tight LP relaxation (most network design and facility location), is dominated by continuous variables, has constraints too complex for QUBO penalty encoding, or when provable optimality bounds are required [19, 20].

### 2.5 — Hypergraph-Based Approaches for Higher-Order Interactions

The question of whether QUBO can handle constraints involving more than two variables reveals a fundamental limitation: it cannot do so natively. Every higher-order interaction (three or more variables) must be decomposed into pairwise terms through quadratisation (Section 2.6) [14, 26]. The emerging landscape of hypergraph-based approaches addresses this limitation directly.

**Motzkin-Straus extensions.** The classical Motzkin-Straus theorem connects the maximum clique problem to continuous quadratic optimisation on a standard graph. Its extensions to hypergraphs enable formulations where higher-order interactions — naturally arising in k-SAT, graph colouring, resource allocation, and scheduling — are represented as hyperedges connecting three or more nodes, preserving the multi-variable interaction structure that QUBO destroys [28].

**HypOp.** Heydaribeni et al. (2024, Nature Machine Intelligence) introduced HypOp, a framework using hypergraph neural networks for solving higher-order constrained combinatorial optimisation problems with arbitrary cost functions [27]. HypOp generalises graph neural network approaches to the hypergraph setting, enabling scalable solution of problems where constraints naturally involve more than two variables [27]. Key features include distributed and parallel training for scalability, transfer learning across different cost functions on the same hypergraph, and a fine-tuning step using simulated annealing that significantly improves solution accuracy [27]. Benchmarks show HypOp outperforming existing unsupervised learning-based solvers and generic optimisation methods on hypergraph MaxCut, SAT, and resource allocation problems, with linear runtime scaling compared to exponential scaling for simulated annealing on real hypergraphs [27].

**PUBO as hypergraph optimisation.** PUBO/HUBO problems map naturally to weighted hypergraphs: each variable is a node, and each polynomial term of degree d corresponds to a hyperedge connecting d nodes [28]. Classical hypergraph partitioning algorithms (hMETIS, PaToH, KaHyPar) could potentially be adapted for PUBO decomposition, preserving higher-order structure within subproblems while minimising cross-partition interactions — though this adaptation has not yet been systematically developed.

**Gauged local quantum annealing.** An innovative approach published in Communications Physics (2025) maps HUBO problems to quantum Z₂ lattice gauge theory on a dual graph, achieving at least one order of magnitude speedup over standard local quantum annealing [25]. The gauge operators exploit symmetry analogous to the quantum Zeno effect to keep the system near the instantaneous ground state, and — critically — the approach works directly on HUBO structure without requiring quadratisation [25].

The hypergraph perspective reveals that the QUBO restriction to pairwise interactions is not merely an inconvenience — it forces the representation of inherently multi-dimensional relationships into a two-dimensional framework, analogous to projecting a 3D object onto a 2D plane with inevitable information loss.

### 2.6 — Practical Quadratization Techniques

When QUBO encoding is necessary — because the target hardware requires pairwise interactions — quadratisation provides systematic procedures for reducing higher-order terms to quadratic form [14, 26, 29].

**Rosenberg reduction (1975).** The foundational technique replaces a product xᵢxⱼ with an auxiliary variable y and adds the penalty P(xᵢxⱼ - 2xᵢy - 2xⱼy + 3y) to enforce y = xᵢxⱼ [26, 29]. Each reduction introduces one auxiliary variable and requires P to be tuned large enough to enforce the equivalence. For a cubic term xᵢxⱼxₖ, one application of Rosenberg replaces xᵢxⱼ with auxiliary y, yielding the quadratic term yxₖ. Recursive application handles arbitrary polynomial degree [26, 29].

**Ising-space reduction.** Alternative techniques operate in the Ising spin representation (σ ∈ {-1, +1}) rather than the binary representation (x ∈ {0, 1}), exploiting the algebraic simplification that σ² = 1 in Ising space. This can reduce the number of auxiliary variables needed for certain problem structures [26].

**Compressed quadratisation.** Semenov et al. (2025) and Boros and Gruber (2014) developed techniques that reduce auxiliary variable requirements by identifying shared subexpressions across multiple higher-order terms, compressing the quadratisation overhead [26, 29]. For structured problems where many higher-order terms share common variables, compressed quadratisation can substantially reduce the auxiliary variable count compared to naive term-by-term reduction.

**The auxiliary-variable cost.** The overhead of quadratisation is significant and multifaceted [14, 26]. First, the variable count increases: an n-body interaction term may require O(n) auxiliary variables, and problems with many higher-order terms can see their variable count double or triple [14]. Second, the energy landscape is distorted: auxiliary variables create small artificial barriers and introduce spurious local minima that are artefacts of the encoding rather than features of the original problem [14, 15]. Third, the search space expands: additional auxiliary variables increase the space the solver must explore, while penalty terms enforcing auxiliary variable constraints add further complexity [14].

Nagies et al. (2025) quantified this cost directly: for 3-SAT instances, QUBO formulations after quadratisation required up to an order of magnitude more qubits than the native PUBO representation, and exact diagonalisation revealed that PUBO formulations exhibit larger minimum energy gaps during quantum annealing sweeps — translating to potentially exponentially faster annealing times by the adiabatic theorem [14].

### 2.7 — The Formulation–Decomposition Trade-Off

The analysis across Sections 2.1–2.6 reveals a central asymmetry that governs practical solver deployment: advanced formulations preserve structure but lack scale-out infrastructure, while QUBO destroys structure but benefits from mature decomposition methods [4, 5, 39, 40].

**The QUBO decomposition ecosystem.** QUBO has a rich and rapidly maturing decomposition landscape (detailed in Part 7). DQAOA achieves ~99% approximation on 1,000-variable dense QUBOs with GPU acceleration [39]. Multilevel/multigrid approaches scale to 26,588-node problems [40]. Circuit cutting enables larger-than-device computations. Quantagonia's HybridSolver provides provably optimal decomposition within a branch-and-bound framework [41]. D-Wave's Leap Hybrid handles up to 1M+ variables through internal decomposition [22]. These approaches are production-ready or nearing production readiness.

**The advanced formulation gap.** No published work has proposed a comprehensive distributed algorithm specifically designed for PUBO/HUBO problems. Scale-out for constraint-preserving QAOA faces the fundamental challenge of decomposing while maintaining global feasibility: when constraints span qubits assigned to different sub-circuits, the mixer must be modified accordingly, and no general framework exists. GAS for CPBO requires coherent execution of the full Grover oracle, which inherently resists decomposition. Native circuit formulations rely on generic circuit cutting with exponential overhead in the number of cuts.

**Resolving the asymmetry.** Several theoretical pathways could bridge this gap. Hypergraph partitioning could enable native PUBO decomposition while preserving higher-order interactions. The DQAOA framework is formulation-agnostic in principle and could be extended to handle multi-variable correlations. Two-Step QAOA's separation of constraint satisfaction from cost optimisation could naturally support constraint-aware decomposition. ADMM and Benders decomposition have natural generalisations to polynomial cost functions. The convergence hypothesis suggests the trade-off may be temporary, with PUBO-native distributed frameworks likely appearing in 2025–2027, and constrained formulation decomposition following in 2027–2030 as fault-tolerant hardware matures.

This formulation–decomposition trade-off is the field's most important open problem (Cross-cutting principle 7). The strategic implication is clear: investing in structure-preserving formulations is essential for long-term quantum advantage, but production deployment requires parallel investment in decomposition infrastructure for these advanced formulations.

### 2.8 — Why QUBO as a Universal Interchange Format Is Limiting

QUBO's role as the universal interchange format for quantum optimisation — the common language through which all problems pass before reaching quantum hardware — is limiting for three interconnected reasons [4, 5, 19].

**The lossy compression analogy.** Standardising on QUBO is analogous to requiring all images to pass through a low-resolution JPEG before processing: information is irreversibly lost during encoding, and no amount of downstream sophistication can recover it [4, 5]. The constraint hierarchy, symmetry structure, decomposition boundaries, and variable-type semantics that classical MIP solvers exploit are destroyed in the flat Q-matrix [4, 5, 6]. Gurobi's assessment is direct: QUBOs cannot directly support continuous variables, cannot directly support constraints, and cannot prove optimality [7].

**The multi-format alternative.** The emerging approach is not to replace QUBO with another single universal format, but to support multiple formulations matched to solver capabilities [4, 5, 19, 22]:

*Classical MIP* (Gurobi, CPLEX) for constrained problems where LP relaxation is tight and optimality proofs are needed — accepting LP/MIP standard formats natively [4, 5].

*Structured combinatorial models* (Stride's DAG format, Hexaly's native format) for routing, scheduling, and assignment problems where list/set variables eliminate encoding overhead [19, 20, 22].

*QUBO/Ising* for dense, fully connected quadratic problems where quantum-inspired hardware (Fujitsu DA, Toshiba SQBM+) operates in its native regime — the specific problem class where QUBO encoding destroys the least information [4, 5, 19].

*Constraint-preserving circuit specifications* (XY-mixer QAOA, Choco-Q) for constrained optimisation on gate-based quantum hardware where feasibility enforcement through circuit architecture is possible [10, 11, 12, 13].

*PUBO/HUBO* for problems with natural higher-order interactions targeting either gate-based hardware or specialised HUBO solvers like HOBOTAN [14, 15, 25].

**The Markowitz analogy.** Portfolio optimisation is the reference structural analogy for understanding when QUBO encoding is appropriate versus destructive (Cross-cutting principle 6). The Markowitz mean-variance model is inherently a dense quadratic problem — the covariance matrix couples every asset to every other asset. Adding partition constraints (invest at least X% in each sector) creates a dense quadratic objective with structural constraints. This is the regime where quantum-inspired hardware and QUBO encoding align well, because the problem is natively dense and quadratic. Conversely, vehicle routing is inherently sparse and sequential — encoding it as a dense QUBO matrix destroys the sparsity and sequentiality that specialised algorithms exploit [19, 20].

The practical recommendation is to match formulation to solver capability: design classically using the richest formulation the solver supports, and prepare the pipeline so quantum sub-solvers can substitute at the QUBO or structured-variable level when competitive (Cross-cutting principle 8).

---

## Reference List

[1] Albash, T. & Lidar, D. A. "Adiabatic quantum computation." Reviews of Modern Physics, 90, 015002, 2018. https://journals.aps.org/rmp/abstract/10.1103/RevModPhys.90.015002

[2] Lucas, A. "Ising formulations of many NP problems." Frontiers in Physics, 2, article 5, 2014. https://www.frontiersin.org/articles/10.3389/fphy.2014.00005/full

[3] Kadowaki, T. & Nishimori, H. "Quantum annealing in the transverse Ising model." Physical Review E, 58, 5355, 1998. https://journals.aps.org/pre/abstract/10.1103/PhysRevE.58.5355

[4] Hadfield, S., Wang, Z., O'Gorman, B., Rieffel, E. G., Venturelli, D. & Biswas, R. "From the Quantum Approximate Optimization Algorithm to a Quantum Alternating Operator Ansatz." Algorithms, 12(2), 34, 2019. https://www.mdpi.com/1999-4893/12/2/34

[5] Blekos, K. et al. "A review on Quantum Approximate Optimization Algorithm and its variants." Physics Reports, 1068, 1–127, 2024. https://www.sciencedirect.com/science/article/pii/S0370157323003739

[6] Quinton, F. A. et al. "Quantum annealing applications, challenges and limitations for optimisation problems compared to classical solvers." Scientific Reports, 15, 96220, 2025. https://www.nature.com/articles/s41598-025-96220-2

[7] Kerrisdale Capital. "D-Wave Quantum Inc (QBTS) — Past-Gen Computing." Investment research report, April 2025. https://www.kerrisdalecap.com

[8] Krol, A. et al. "An optimization case study for solving a transport robot scheduling problem on quantum-hybrid and quantum-inspired hardware." Scientific Reports, 13, 18310, 2023. https://www.nature.com/articles/s41598-023-45368-2

[9] Müller, M. et al. "Comparative Studies of Quantum Annealing, Digital Annealing, and Classical Solvers for Reaction Network Pathway Analysis and mRNA Codon Selection." arXiv:2509.09862, 2025. https://arxiv.org/abs/2509.09862

[10] Fuchs, F. G. et al. "Constraint preserving mixers for the quantum approximate optimization algorithm." Algorithms, 15(6), 202, 2022. https://arxiv.org/abs/2203.06095

[11] Wang, Z., Rubin, N. C., Dominy, J. M. & Rieffel, E. G. "XY mixers: analytical and numerical results for the quantum alternating operator ansatz." Physical Review A, 101(1), 012320, 2020. https://journals.aps.org/pra/abstract/10.1103/PhysRevA.101.012320

[12] Hess, M. et al. "Efficient QAOA Architecture for Solving Multi-Constrained Optimization Problems." arXiv:2506.03115, 2025. https://arxiv.org/abs/2506.03115

[13] Xiang, D. et al. "Choco-Q: Commute Hamiltonian-based QAOA for Constrained Binary Optimization." IEEE HPCA 2025, 275–289. https://ieeexplore.ieee.org/document/HPCA2025

[14] Nagies, S. et al. "Boosting quantum annealing performance through direct polynomial unconstrained binary optimization." Quantum Science and Technology, 10, 035008, 2025. https://arxiv.org/abs/2412.04398

[15] Stein, J. et al. "Evidence that PUBO outperforms QUBO when solving continuous optimization problems with the QAOA." GECCO '23 Companion, 2023. https://arxiv.org/abs/2305.03390

[16] Gilliam, A., Woerner, S. & Gonciulea, C. "Grover adaptive search for constrained polynomial binary optimization." Quantum, 5, 428, 2021. https://quantum-journal.org/papers/q-2021-04-08-428/

[17] Sano, Y. et al. "Accelerating Grover Adaptive Search: Qubit and Gate Count Reduction Strategies With Higher Order Formulations." IEEE Transactions on Quantum Engineering, 5, 1, 2024. https://ieeexplore.ieee.org/document/10506799

[18] Prog-QAOA: "Framework for resource-efficient quantum optimization through classical programs." Quantum, 9, 1663, 2025. https://quantum-journal.org/papers/q-2025-03-20-1663/

[19] D-Wave Press Release. "D-Wave Introduces New Hybrid Quantum Solver at Qubits 2024." September 2024. https://www.dwavequantum.com/company/newsroom/press-release/

[20] Hexaly (formerly LocalSolver). Product documentation and benchmark results, 2024–2026. https://www.hexaly.com

[21] D-Wave Documentation. "Leap Service's Hybrid Solvers." https://docs.dwavequantum.com/en/latest/industrial_optimization/leap_hybrid.html

[22] Osaba, E. & Miranda-Rodriguez, E. "A Comprehensive Analysis of D-Wave's Hybrid Quantum Solvers." arXiv:2410.07980, October 2024. https://arxiv.org/abs/2410.07980

[23] Ender, S. et al. "Parity Quantum Optimization: Encoding Constraints." Frontiers in Quantum Science and Technology, 2, 2023. https://www.frontiersin.org/journals/quantum-science-and-technology. Building on Lechner, Hauke, Zoller (2015) LHZ architecture.

[24] Feedback-Based Quantum Strategies for Constrained Combinatorial Optimization Problems. arXiv:2502.14369, 2025. https://arxiv.org/abs/2502.14369

[25] Li, Z. et al. "Speedup of high-order unconstrained binary optimization using quantum Z₂ lattice gauge theory." Communications Physics, 8, 142, 2025. https://www.nature.com/articles/s42005-025-01234-5

[26] Boros, E. & Gruber, A. "On quadratization of pseudo-Boolean functions." arXiv:1404.6538, 2014. https://arxiv.org/abs/1404.6538

[27] Heydaribeni, N. et al. "Distributed constrained combinatorial optimization leveraging hypergraph neural networks." Nature Machine Intelligence, 6, 664–672, 2024. https://www.nature.com/articles/s42256-024-00833-7

[28] Motzkin, T. S. & Straus, E. G. "Maxima for graphs and a new proof of a theorem of Turán." Canadian Journal of Mathematics, 17, 533–540, 1965. For hypergraph extensions see: Frankl, P. & Füredi, Z. "Extremal problems whose solutions are the blowups of the small Witt-designs." Journal of Combinatorial Theory, Series A, 52(1), 129–147, 1989. https://www.sciencedirect.com/science/article/pii/0097316589900647

[29] Rosenberg, I. G. "Reduction of bivalent maximization to the quadratic case." Cahiers du Centre d'Études de Recherche Opérationnelle, 17, 71–74, 1975. https://link.springer.com/article/10.1007/BF02022967

[30] Ponce, M. et al. "Graph decomposition techniques for solving combinatorial optimization problems with variational quantum algorithms." Quantum Information Processing, 24, 60, 2025. https://link.springer.com/article/10.1007/s11128-024-04609-x

[31] Lucas, A. "Ising formulations of many NP problems." Frontiers in Physics, 2, article 5, 2014. https://www.frontiersin.org/articles/10.3389/fphy.2014.00005/full

[32] Farhi, E. et al. "Quantum Computation by Adiabatic Evolution." arXiv:quant-ph/0001106, 2000. https://arxiv.org/abs/quant-ph/0001106. Published: Science, 292, 472–476, 2001.

[33] Johnson, M. W. et al. "Quantum annealing with manufactured spins." Nature, 473, 194–198, 2011. https://www.nature.com/articles/nature10012

[34] Farhi, E., Goldstone, J. & Gutmann, S. "A Quantum Approximate Optimization Algorithm." arXiv:1411.4028, 2014. https://arxiv.org/abs/1411.4028

[35] Glover, F., Kochenberger, G. & Du, Y. "A Tutorial on Formulating and Using QUBO Models." arXiv:1811.11538, 2018. https://arxiv.org/abs/1811.11538

[36] Shaydulin, R. et al. "Alignment between initial state and mixer improves QAOA performance for constrained optimization." npj Quantum Information, 9, article 121, 2023. https://www.nature.com/articles/s41534-023-00787-5

[37] Larocca, M. et al. "Mixer-phaser ansätze for quantum optimization with hard constraints." Quantum Machine Intelligence, 4, article 17, 2022. https://link.springer.com/article/10.1007/s42484-022-00069-x

[38] King, A. D. et al. "Beyond-classical computation in quantum simulation." Science, 388, 199–204, 2025. https://www.science.org/doi/10.1126/science.ado6285

[39] Kim, S. et al. "Distributed Quantum Approximate Optimization Algorithm on a Quantum-Centric Supercomputing Architecture." arXiv:2407.20212, 2024/2025. https://arxiv.org/abs/2407.20212

[40] NASA QuAIL / USRA / University of Delaware. "A Multilevel Approach for Solving Large-Scale QUBO Problems." arXiv:2408.07793, August 2024. https://arxiv.org/abs/2408.07793

[41] Quantagonia. "Solving QUBOs to Proven Optimality." Technical blog series, 2022–2025. https://www.quantagonia.com/blog

---

*End of Part 2 — Problem Formulation & Encoding*
*Total scope: 8 questions answered (2.1–2.8), covering how real-world problems are translated into solver-ready forms and what structural information is preserved or destroyed.*