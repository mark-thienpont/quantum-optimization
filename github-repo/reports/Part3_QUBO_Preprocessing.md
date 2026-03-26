# Part 3 — QUBO Preprocessing, Simplification & Matrix Methods

**Quantum & Classical Combinatorial Optimization — Integrated Report Series**

**Author:** Mark Thienpont
**Date:** March 2026
**Scope:** What can be done to simplify a problem before handing it to a solver — covering QUBO-level preprocessing techniques, graph-level reductions for clique and independent-set problems, Q-matrix symmetry exploitation, spectral decomposition methods, variable reordering for block-diagonal structure, the interaction between graph structure and Q-matrix decomposition for dense problems, and the end-to-end practical workflow.

---

## Table of Contents

1. Executive Summary
2. Terminology List
3. Main Text
   - 3.1 — Established Preprocessing Techniques for QUBO
   - 3.2 — Graph-Level Reduction Rules for Clique and Independent-Set Problems
   - 3.3 — Symmetry and Near-Symmetry Exploitation in the Q-Matrix
   - 3.4 — Q-Matrix Transformations: Spectral and Low-Rank Methods
   - 3.5 — Variable Reordering for Near-Block-Diagonal Form
   - 3.6 — Q-Matrix vs Graph-Structure Decomposition for Dense Problems
   - 3.7 — End-to-End Practical Workflow for Large-Scale Clique Problems
4. Reference List

---

## Executive Summary

This report examines the preprocessing and simplification techniques available to practitioners before a QUBO or clique/independent-set problem is submitted to a solver. The strategic motivation is clear: any variable fixed or subproblem separated during preprocessing reduces the effective problem size exponentially, often delivering orders-of-magnitude improvements in solve time that no solver-level improvement can match.

Seven questions are addressed, progressing from established QUBO-level techniques through graph-level reductions to Q-matrix-level methods, and culminating in a practical end-to-end workflow.

At the QUBO level, roof duality (QPBO) is the most established technique, using a network flow computation to identify variables whose optimal values can be predetermined — yielding so-called "persistencies" [1, 2]. For sparse, structured problems such as minimum vertex cover, roof duality combined with probing and Boolean consensus can solve instances with up to 500,000 nodes exactly through preprocessing alone [1, 2]. However, for dense problems the technique becomes substantially less effective as the Q-matrix fill ratio increases [1, 2]. Additional QUBO preprocessing includes coefficient reduction, trivial reductions (fixing variables with clearly dominant diagonal entries), implication analysis, and sparse graph decomposition into connected components [1, 3].

At the graph level — specifically for maximum weight independent set (MWIS), maximum weight clique (MWC), and minimum weight vertex cover (MWVC) problems — a rich taxonomy of reduction rules has been developed and recently surveyed comprehensively by Großmann, Langedal, and Schulz (2024) [4]. These rules operate on the original graph structure before QUBO construction and include pendant vertex removal, dominated vertex elimination, simplicial vertex inclusion, twin reduction, funnel reductions, k-core decomposition, and colouring-based bounds [4, 5]. A 2025 breakthrough (ACDA25) applies graph neural networks to accelerate the screening of which reduction rules to apply, achieving within 1% of exhaustive reduction quality at 4× the speed [6]. These graph-level reductions are essential because they operate on the problem's native structure — precisely the information that QUBO encoding obscures (Cross-cutting principle 2).

At the Q-matrix level, symmetry exploitation, spectral decomposition, and variable reordering methods aim to reveal structure within the QUBO matrix that solvers can exploit. Semi-symmetry factoring and eigenvalue analysis can provide heuristic guidance for annealing schedules [7, 8]. However, for vertex-weighted variants of clique and independent-set problems — the regime most relevant to the railway rescheduling and scheduling applications motivating this research programme — the research base is thin, representing a significant gap [7, 8]. Variable reordering methods (Reverse Cuthill-McKee, nested dissection, spectral clustering, community detection) can transform a Q-matrix into near-block-diagonal form, enabling decomposition into weakly coupled subproblems [9, 10, 11]. But for problems with inherently dense Q-matrices — such as the maximum weight clique problem where every pair of non-adjacent vertices generates an interaction — Q-matrix decomposition fails fundamentally, and successful decomposition must operate on the original graph structure [7, 9, 12].

The central practical insight is that preprocessing should proceed in layers: first apply graph-level reductions (which are cheap and can be dramatic), then assess Q-matrix structure (sparsity, near-block-diagonal potential), then apply QUBO-level simplifications (roof duality, coefficient reduction), and only then submit the reduced problem to a solver. For large-scale instances, this layered approach can reduce effective problem sizes by 10–100× before any quantum or classical solver is invoked [1, 4, 12].

---

## Terminology List

| Term | Definition |
|------|-----------|
| **Block-diagonal form** | A matrix structure where non-zero entries are concentrated in diagonal blocks, with zeros (or near-zeros) in off-diagonal regions, enabling independent processing of each block [9, 10]. |
| **Boolean consensus** | Exhaustive expansion of detected linear and quadratic persistencies in QUBO preprocessing; extends roof duality by propagating fixed-variable implications [1, 2]. |
| **Chromatic number** | The minimum number of colours needed to colour a graph such that no two adjacent vertices share a colour; provides bounds on clique and independent-set sizes [4]. |
| **Coefficient reduction** | A QUBO preprocessing technique that tightens Q-matrix coefficients without changing the optimal solution, improving the effectiveness of subsequent techniques [1, 3]. |
| **Colouring bound** | An upper bound on the maximum clique size (or lower bound on independent-set size) derived from graph colouring; used to prune search in branch-and-bound [4, 5]. |
| **Community detection** | The identification of groups of densely connected nodes within a graph; Louvain and Leiden algorithms are the most widely used methods [9, 10, 11]. |
| **Connected component** | A maximal subgraph in which every pair of vertices is connected by a path; independent components can be solved separately [1, 3]. |
| **Dominated vertex** | A vertex v where N[u] ⊆ N[v] for some adjacent vertex u; in MWIS, v can be excluded if ω(v) ≤ ω(u) [4, 5]. |
| **Eigenvalue decomposition** | Factorisation of a matrix Q = VΛVᵀ where Λ is diagonal (eigenvalues) and V is orthogonal (eigenvectors); reveals spectral structure of the Q-matrix [7, 8]. |
| **Funnel reduction** | A graph reduction rule for MWIS where vertices u, v form a u-v-funnel (N(v)\{u} is a clique); under weight conditions, v can be folded into its neighbourhood [4, 6]. |
| **Graph colouring** | The assignment of colours to vertices such that no two adjacent vertices share a colour; the chromatic number provides clique bounds [4, 5]. |
| **Implication analysis** | A preprocessing technique that identifies logical consequences of variable fixings (if x=1 then y must be 0) to propagate reductions [1, 3]. |
| **Increasing transformation** | A graph transformation that increases the MWIS weight while preserving optimal structure, used in preprocessing to simplify the problem [4]. |
| **k-core** | The maximal subgraph in which every vertex has degree at least k; k-core decomposition provides a hierarchy of increasingly dense subgraphs [4, 5]. |
| **Louvain algorithm** | A greedy agglomerative community detection method that optimises modularity; commonly used for graph partitioning and Q-matrix reordering [9, 10, 11]. |
| **Low-rank decomposition** | Approximation of a matrix Q ≈ Q_low + Q_sparse where Q_low has low rank, enabling efficient computation for the structured component [7, 8]. |
| **MWIS (Maximum Weight Independent Set)** | The problem of finding an independent set with maximum total vertex weight in a weighted graph; NP-hard in general [4, 5]. |
| **MWC (Maximum Weight Clique)** | The problem of finding a clique with maximum total vertex weight; complementary to MWIS on the complement graph [4, 5]. |
| **Nested dissection** | A graph ordering method that recursively finds separating vertex sets, placing them last in the ordering; produces fill-reducing orderings for sparse matrix factorisation [9]. |
| **Pendant vertex** | A vertex of degree 1; in MWIS, a pendant vertex can be included if its weight exceeds its neighbour's weight, or its neighbour can be included otherwise [4]. |
| **Persistency** | A variable whose value in any optimal solution can be determined in polynomial time; roof duality identifies strong and weak persistencies [1, 2]. |
| **Probing** | Tentatively fixing a variable to 0 or 1 and propagating implications to identify forced assignments or contradictions [1, 2]. |
| **QPBO (Quadratic Pseudo-Boolean Optimisation)** | An algorithmic framework implementing roof duality for binary quadratic functions via max-flow computation on an auxiliary network; the standard tool for QUBO persistency identification [1, 2]. |
| **Reverse Cuthill-McKee (RCM)** | A graph-based matrix reordering algorithm that minimises bandwidth by performing a breadth-first traversal and reversing the ordering [9]. |
| **Roof duality** | A relaxation technique for QUBO that provides a lower bound and identifies variables fixable at optimality via a max-flow computation on a network with 2n+2 vertices [1, 2]. |
| **Simplicial vertex** | A vertex whose neighbourhood forms a clique; in MWIS, a simplicial vertex of maximum weight in its neighbourhood can be included in the optimal solution [4, 5]. |
| **Sparse graph decomposition** | Identifying connected components or weakly connected subgraphs in the QUBO interaction graph, enabling independent solution of each component [1, 3]. |
| **Spectral clustering** | A graph partitioning method using eigenvectors of the Laplacian or adjacency matrix to identify communities; applicable to Q-matrix reordering [9, 10]. |
| **Strong persistency** | A variable value that is guaranteed optimal regardless of the values of other unfixed variables; identified by roof duality [1, 2]. |
| **Trivial reduction** | Fixing QUBO variables whose optimal value is immediately obvious from the Q-matrix (e.g., all-positive row/column sums imply x=0) [1, 3]. |
| **Twin reduction** | A graph reduction for pairs of vertices with identical or near-identical neighbourhoods; one can be removed or folded [4, 5]. |
| **Weak persistency** | A variable value that is optimal given the current best-known assignment of other variables; weaker guarantee than strong persistency but still useful [1, 2]. |

---

## Main Text

### 3.1 — Established Preprocessing Techniques for QUBO

Preprocessing a QUBO instance before solver submission can dramatically reduce effective problem size, improving both solution quality and solve time. The established techniques fall into five categories [1, 2, 3].

**Roof duality and QPBO.** Roof duality is the most powerful general-purpose QUBO preprocessing technique [1, 2]. Given a QUBO instance min xᵀQx, roof duality constructs an auxiliary network with 2n+2 vertices (two nodes per variable plus source and sink) and computes a maximum flow. The resulting min-cut identifies variables whose optimal values can be predetermined — so-called persistencies [1, 2]. Strong persistencies are values guaranteed optimal regardless of other variables' assignments; weak persistencies are conditional on the current best-known assignment [1, 2].

The computational framework was developed by Boros, Hammer, and collaborators from the 1990s onward, with the most comprehensive treatment in Boros et al. (2006/2008) [1]. The algorithmic implementation (QPBO) by Kolmogorov (2014), with Python bindings via PyQpbo/PyStruct, is the standard tool [2]. The computation runs in polynomial time — specifically O(n³) for the max-flow computation — making it practical for instances with thousands of variables [1, 2].

For sparse, structured problems, the effectiveness can be remarkable. Boros et al. demonstrated that QUBO problems corresponding to minimum vertex cover instances with up to 500,000 nodes could be solved exactly through preprocessing alone — the combination of roof duality, probing, and Boolean consensus identified the optimal value of every variable without any search [1]. For relatively sparse problems including MAX-2-SAT and sparse Max-Cut, substantial reductions are typical at low computational cost [1, 2].

However, for dense problems the technique becomes markedly less effective [1, 2]. The fundamental reason is that in a densely connected QUBO, almost every variable interacts with almost every other variable, creating strong mutual dependencies that prevent individual variables from being fixed independently. Empirical evaluation shows that as density increases toward full connectivity, the percentage of variables fixed by roof duality drops toward zero [1, 2]. This is consistent with the broader principle that sparse QUBO instances are in a structurally different regime from dense ones (Cross-cutting principle 1).

**Coefficient reduction.** Q-matrix coefficients can sometimes be tightened without changing the optimal solution by analysing the range of each variable's contribution to the objective [1, 3]. If a variable's coefficient can be reduced while preserving optimality, the resulting Q-matrix has smaller magnitudes, improving numerical conditioning and the effectiveness of subsequent techniques [3].

**Probing.** Probing tentatively fixes a variable to 0 or 1 and propagates implications to detect forced assignments, contradictions, or tighter bounds on other variables [1, 2]. Iterated probing — applying the technique to all variables in sequence, repeating until no further fixings are found — extends the reach of roof duality at additional but still polynomial computational cost [1].

**Implication analysis.** Logical implications between variables (if x₁ = 1 then x₂ must equal 0) can be extracted from the Q-matrix structure and propagated to reduce the problem. This is particularly effective for QUBO instances derived from constraint satisfaction problems, where the penalty structure creates natural implication chains [1, 3].

**Sparse graph decomposition and trivial reductions.** The interaction graph of a QUBO (vertices = variables, edges = non-zero off-diagonal Q entries) often decomposes into connected components that can be solved independently [1, 3]. Even partial decomposition — identifying weakly connected subgraphs — enables parallel solving and reduces per-subproblem complexity. Trivial reductions include fixing variables where the Q-matrix structure makes the optimal value obvious: if all interactions involving variable xᵢ are such that xᵢ = 0 (or xᵢ = 1) is always preferable regardless of other variables, the fixing is immediate [3].

*Author's assessment:* The preprocessing landscape for general QUBO is well-established but has not seen major algorithmic breakthroughs in recent years. The primary advance has been in computational efficiency (faster max-flow implementations, parallelised probing) rather than fundamentally new techniques. The most impactful recent developments are at the graph level (Section 3.2), not the Q-matrix level.

### 3.2 — Graph-Level Reduction Rules for Clique and Independent-Set Problems

For maximum weight independent set (MWIS), maximum weight clique (MWC), and minimum weight vertex cover (MWVC) problems, a rich taxonomy of graph-level reduction rules operates on the original problem structure before QUBO construction [4, 5, 6]. These reductions are complementary to QUBO-level preprocessing and are often dramatically more effective because they exploit structural properties that the Q-matrix representation obscures.

A comprehensive survey by Großmann, Langedal, and Schulz (2024) catalogues the complete landscape of published reduction rules for MWIS [4]. The rules are organised into categories based on their structural mechanisms.

**Neighbourhood-based reductions.** *Pendant vertex removal:* A vertex of degree 1 (connected to exactly one neighbour) can be resolved immediately — the heavier of the pendant and its neighbour is included, and the other is excluded [4]. *Dominated vertex elimination:* If N[u] ⊆ N[v] for adjacent vertices u and v with ω(v) ≤ ω(u), then v can be excluded from any MWIS without loss of optimality [4, 5]. *Simplicial vertex inclusion:* A vertex whose neighbourhood forms a clique, and whose weight is at least the maximum neighbourhood weight, can be included in the MWIS [4, 5]. *Twin reduction:* Pairs of vertices with identical closed neighbourhoods can be handled by including the heavier vertex and excluding the lighter [4].

**Extended structural reductions.** *Funnel reduction:* When vertices u, v form a u-v-funnel (N(v)\{u} is a clique), weight-dependent rules allow folding v into its neighbourhood, reducing the problem size while preserving the optimal solution structure [4, 6]. *Single-edge reductions:* For adjacent vertices u, v, if the weight of v's private neighbourhood satisfies certain bounds relative to u's weight, neighbours can be excluded [4]. *Neighbourhood clique cover:* If the neighbourhood of a vertex can be covered by few cliques whose total weight is bounded, the vertex can be included [4].

**Structural decomposition reductions.** *k-core decomposition:* The k-core hierarchy partitions the graph into nested subgraphs of increasing minimum degree. Vertices in low-k cores can often be resolved without affecting the structure of the denser core, providing a natural preprocessing hierarchy [4, 5]. *Colouring bounds:* A valid k-colouring of the graph's complement provides an upper bound on the maximum clique size; this bound can be used to prune branches in exact algorithms and to identify vertices that cannot participate in optimal solutions [4, 5].

**Increasing transformations.** Certain graph transformations increase the MWIS weight while preserving the ability to reconstruct the original optimal solution. These include adding edges between non-adjacent vertices in common neighbourhoods and transferring weight between dominated vertices [4].

**Effectiveness and limitations.** The recent ACDA25 paper by Großmann et al. (2025) introduced a GNN-based screening algorithm that predicts which vertices are amenable to reduction before attempting the (potentially expensive) reduction computation [6]. The approach achieves within 1% of exhaustive reduction quality at approximately 4× the speed, making advanced reductions practical for large instances [6]. Reduction rules are most effective on sparse graphs where structural features (pendants, dominated vertices, simplicial vertices) are abundant. For dense graphs — and particularly for the complement graphs relevant to maximum clique — the original graph may be too sparse for effective reduction, while the complement is too dense.

**Relevance to vertex-weighted variants.** The extension of reduction rules from unweighted to weighted graphs is non-trivial. Many classical rules (e.g., simplicial vertex inclusion) require weight-dependent conditions that are stricter than the unweighted case [4]. The comprehensive survey by Großmann et al. (2024) specifically addresses the weighted case, providing the most complete treatment available [4]. For the MWIS formulation used in the railway rescheduling application motivating this research programme — where node weights are derived from delay reduction scores — these weighted rules are directly applicable.

### 3.3 — Symmetry and Near-Symmetry Exploitation in the Q-Matrix

Exploiting symmetries and near-symmetries of the Q-matrix can reduce the effective search space and provide heuristic guidance for quantum and classical solvers [7, 8].

**Semi-symmetry factoring.** A Q-matrix with semi-symmetry (Q ≈ Q_symmetric + Q_skew where Q_skew is small) can be factored to expose the dominant symmetric component. The symmetric part determines the problem's primary energy landscape, while the skew-symmetric residual represents perturbations. Solvers can be initialised or guided by the symmetric component's spectral structure [7].

**Eigenvalue decomposition for heuristic guidance.** The eigenvalue decomposition Q = VΛVᵀ of the Q-matrix (or its symmetrised version) provides information about the energy landscape structure. The leading eigenvector (corresponding to the largest-magnitude eigenvalue) indicates the direction of greatest energy variation. For quantum annealing, this information can guide annealing schedules — spending more anneal time in the phase where the dominant eigenvalue directions are being resolved [7, 8]. For QAOA, spectral information can inform initial parameter choices, potentially improving convergence.

**QAOA symmetry exploitation.** When the QUBO exhibits symmetries (e.g., the Q-matrix is invariant under variable permutations corresponding to graph automorphisms), QAOA circuits can be designed to exploit these symmetries. The dynamical Lie algebra analysis discussed in Part 1 (Section 1.4) connects symmetry structure to barren plateau avoidance: ansätze respecting problem symmetries have smaller Lie algebras and are less susceptible to gradient vanishing [7, 8, 13]. The Grover-mixer QAOA (GM-QAOA) variant maximises conserved quantities, effectively exploiting the largest possible symmetry group [13].

**Research gaps for vertex-weighted variants.** The application of symmetry exploitation techniques to vertex-weighted clique and independent-set problems — where the Q-matrix encodes both the adjacency structure and vertex weights — remains underdeveloped [7, 8]. In the unweighted case, graph automorphisms directly correspond to Q-matrix symmetries. In the weighted case, only weight-preserving automorphisms (permutations that also preserve the weight vector) qualify, substantially reducing the exploitable symmetry group. This represents a notable research gap, particularly for weighted MWIS/MWC formulations arising from scheduling and rescheduling applications where weights encode domain-specific priorities.

### 3.4 — Q-Matrix Transformations: Spectral and Low-Rank Methods

Spectral methods applied to the Q-matrix can potentially improve solver performance by revealing latent structure, but their value for dense vertex-weighted problems is limited [7, 8].

**Eigenvalue decomposition.** Computing Q = VΛVᵀ and examining the eigenvalue spectrum reveals the effective dimensionality of the energy landscape. If the eigenvalue spectrum decays rapidly (a few large eigenvalues dominating many small ones), the energy landscape is effectively low-dimensional, and low-rank approximation may capture the essential problem structure at reduced cost [7, 8].

**Low-rank + sparse decomposition.** Decomposing Q ≈ Q_low + Q_sparse, where Q_low is a low-rank matrix capturing global structure and Q_sparse captures local interactions, could in principle enable hierarchical solving: first optimise over the low-rank component (a smooth, broad landscape), then refine using the sparse corrections [7]. This approach has theoretical appeal but limited practical validation for combinatorial optimisation, where the binary constraint makes the low-rank approximation's continuous-variable insights less directly applicable.

**Spectral methods for MWCP and MWIS with dense Q-matrices.** For the maximum weight clique problem, the Q-matrix is inherently dense because the QUBO formulation penalises every pair of non-adjacent vertices — and in typical graphs, the number of non-edges far exceeds the number of edges [7, 8]. This means the Q-matrix has high fill ratio regardless of the original graph's sparsity. In this regime, spectral decomposition reveals few useful structural features: the eigenvalue spectrum is typically smooth without clear gaps, and low-rank approximation captures only a small fraction of the total variation [7, 8].

For MWIS, the Q-matrix density depends on the original graph density. Sparse graphs produce sparse Q-matrices where spectral methods can be informative; dense graphs produce dense Q-matrices where they cannot [7, 8].

**Research gaps.** The systematic application of Q-matrix spectral methods to vertex-weighted clique and independent-set problems is largely unexplored in the published literature [7, 8]. The few existing works focus on unweighted cases or continuous relaxations (SDP). Whether vertex-weight heterogeneity creates exploitable spectral features in the Q-matrix is an open question that could be addressed through computational experimentation on representative instances.

### 3.5 — Variable Reordering for Near-Block-Diagonal Form

When the Q-matrix has a sparsity pattern that admits approximate block-diagonal structure, variable reordering can expose this structure, enabling decomposition into weakly coupled subproblems [9, 10, 11].

**Reverse Cuthill-McKee (RCM).** The RCM algorithm reorders matrix rows and columns to minimise bandwidth — the maximum distance of any non-zero entry from the main diagonal [9]. It performs a breadth-first traversal of the matrix's interaction graph, starting from a peripheral vertex, and reverses the resulting ordering. For banded or locally connected structures, RCM produces a narrow-banded matrix that approximates block-diagonal form. The method is simple, efficient (linear in the number of non-zeros), and widely available in standard sparse matrix libraries [9].

**Nested dissection.** Nested dissection recursively finds vertex separators — small sets of variables whose removal disconnects the interaction graph into roughly equal parts — and orders the separator variables last [9]. This produces a block structure where diagonal blocks are independent (connected by the separator variables only). The quality depends on the existence of small separators, which is guaranteed for planar graphs and graphs with bounded tree-width but not for dense or expander-like graphs [9].

**Spectral clustering.** Using the eigenvectors of the graph Laplacian to partition variables into clusters, spectral clustering identifies groups of strongly interacting variables [9, 10]. The Fiedler vector (eigenvector corresponding to the second-smallest Laplacian eigenvalue) provides a continuous relaxation of the graph bisection problem. Recursive spectral bisection produces a hierarchical block structure. Modern spectral clustering algorithms (normalised cuts, spectral modularity) provide high-quality partitions but at O(n²) or O(n³) cost for eigenvalue computation on dense matrices [10].

**Community detection.** Algorithms like Louvain and Leiden detect community structure by optimising modularity — a measure of how much edge density within communities exceeds what would be expected randomly [9, 10, 11]. When applied to the Q-matrix interaction graph, community detection identifies clusters of variables that interact strongly within clusters and weakly between clusters. The hierarchical divide-and-conquer QUBO approach of arXiv:2512.18464 (December 2025) uses community detection (Louvain algorithm) to partition QUBO graphs, with provable guarantees that the ground state is conserved for subgraph splittings where inter-community interactions are weak relative to intra-community interactions [12].

**Limits of variable reordering.** All reordering methods share a fundamental limitation: they can only expose structure that exists in the Q-matrix. For inherently dense Q-matrices (maximum weight clique, densely constrained problems), no reordering will produce block-diagonal form because every variable genuinely interacts with most other variables [7, 9]. In this regime, variable reordering may still reduce bandwidth and improve cache performance for classical solvers, but it cannot enable meaningful decomposition.

### 3.6 — Q-Matrix vs Graph-Structure Decomposition for Dense Problems

For clique problems with inherently dense Q-matrices, a critical question arises: should decomposition operate on the Q-matrix or on the original graph structure? The answer is unambiguously in favour of graph-structure decomposition [7, 9, 12].

**Why Q-matrix decomposition fails for clique problems.** The maximum weight clique problem formulated as QUBO produces a dense Q-matrix because the penalty terms for non-adjacency generate off-diagonal entries for every non-edge in the graph [7]. A typical graph with n vertices and edge density d has O(n²(1-d)) non-edges, each contributing to the Q-matrix. Even for sparse graphs (d ≈ 0.01), the Q-matrix has O(n²) non-zero entries — it is nearly full. This means that variable reordering, spectral clustering, and community detection applied to the Q-matrix see an almost uniform structure with no useful block-diagonal decomposition [7, 9].

**Graph-structure decomposition works.** The original graph — before QUBO encoding — typically has rich exploitable structure: bounded degree, community structure, tree-decomposable subgraphs, and small vertex separators [4, 5, 12]. Decomposition methods applied to this structure can partition the problem effectively. The hierarchical divide-and-conquer approach (arXiv:2512.18464) operates on the problem graph using community detection, with provable ground-state conservation for splittings where inter-community interactions are weak [12]. The multilevel QUBO approach (NASA QuAIL, arXiv:2408.07793) coarsens the problem graph, not the Q-matrix, to create a hierarchy of progressively smaller problems [14].

**The principle.** For any problem where the Q-matrix is denser than the underlying problem structure — which includes all clique problems, many independent-set problems on dense graphs, and any heavily penalised QUBO — decomposition must operate on the original graph structure, not on the QUBO matrix [7, 9, 12]. This is a specific instance of the broader principle that QUBO encoding destroys exploitable structure (Cross-cutting principle 2): the graph-level sparsity and community structure that enables effective decomposition is invisible in the dense Q-matrix.

### 3.7 — End-to-End Practical Workflow for Large-Scale Clique Problems

The following workflow synthesises the techniques from Sections 3.1–3.6 into a practical pipeline for solving large-scale clique (or equivalently, independent-set or vertex-cover) problems, with scale-dependent recommendations [1, 4, 7, 12].

**Phase 1: Graph-level preprocessing (always apply first).** Apply graph-level reduction rules in the following order, which balances effectiveness against computational cost [4, 6]:

1. *Trivial reductions:* Remove isolated vertices, pendant vertices, and vertices with degree exceeding n-1-k (for maximum clique of size at least k, such vertices cannot participate). Cost: O(n+m).
2. *k-core decomposition:* Compute the k-core hierarchy and remove vertices in cores below the target clique/independent-set size bound. Cost: O(m).
3. *Dominated vertex elimination:* For MWIS, identify and remove dominated vertices where N[u] ⊆ N[v] with ω(v) ≤ ω(u). For weighted instances, apply the weight-dependent conditions from Großmann et al. [4]. Cost: O(nm) in the worst case, but GNN-based screening can reduce this substantially [6].
4. *Simplicial vertex inclusion:* Include simplicial vertices of maximum neighbourhood weight in the MWIS solution. Cost: O(nm).
5. *Funnel and twin reductions:* Apply the more sophisticated rules from the comprehensive survey [4]. Cost: variable, but GNN screening helps.
6. *Colouring bounds:* Compute a greedy colouring to establish bounds; prune variables that cannot participate in improving solutions. Cost: O(nm).

After Phase 1, the reduced graph G' should be substantially smaller than the original G. For sparse real-world graphs, 50–90% reduction is typical [4, 6]. For dense graphs, the reduction may be more modest.

**Phase 2: Structural assessment.** Before QUBO encoding, assess the reduced graph's properties:

- *Is G' sparse?* (density < 0.1): Consider solving directly as an ILP with branch-and-bound (Gurobi, CPLEX), or apply QUBO preprocessing (Phase 3) followed by quantum-inspired solving.
- *Is G' moderately dense?* (density 0.1–0.5): Apply community detection (Louvain) to identify natural decomposition boundaries. If clean communities exist, decompose and solve subproblems independently with coordination.
- *Is G' dense?* (density > 0.5): QUBO encoding will produce a full matrix. Use the original graph structure for any decomposition. Consider quantum-inspired hardware (Fujitsu DA, Toshiba SQBM+) which handles dense QUBO natively, or classical heuristics (tabu search, breakout local search).

**Phase 3: QUBO-level preprocessing (if QUBO encoding is used).** Encode the reduced graph G' as QUBO with appropriate penalty parameters, then apply [1, 2]:

1. *Roof duality / QPBO:* Compute persistencies via max-flow. Fix identified variables.
2. *Iterated probing:* Probe each unfixed variable; propagate implications; repeat until stable.
3. *Connected component decomposition:* If the reduced QUBO interaction graph has multiple components, solve independently.
4. *Variable reordering:* Apply RCM or spectral clustering to the reduced Q-matrix to improve solver cache performance and identify near-block-diagonal structure if present.

**Phase 4: Solver selection based on scale.** The following scale-dependent recommendations reflect current solver capabilities as of early 2026:

| Reduced problem scale | Recommended approach |
|---|---|
| ≤ 200 variables (sparse) | Exact solver: Gurobi/CPLEX ILP or SCIP branch-and-reduce [4] |
| ≤ 200 variables (dense) | D-Wave Advantage2 native QPU (within embedding limits) or exact solver [6, 15] |
| 200 – 5,000 variables | Classical heuristics (tabu search, breakout local search) or quantum-inspired (Fujitsu DA, Toshiba SQBM+) [6, 15, 16] |
| 5,000 – 100,000 variables | Quantum-inspired hardware (Fujitsu DA up to 100K fully connected; SQBM+ up to 10M) or DQAOA decomposition [15, 16, 17] |
| > 100,000 variables | Problem decomposition required: graph-level partitioning + sub-solver routing, multilevel approaches [12, 14, 17] |

*Author's assessment:* This workflow and the scale thresholds above represent the author's synthesis of the techniques surveyed in this report. The thresholds are approximate and instance-dependent — dense instances will hit scaling walls at smaller sizes than sparse ones, and specific problem structure can shift boundaries by an order of magnitude.

---

## Reference List

[1] Boros, E., Hammer, P. L. & Tavares, G. "Preprocessing of unconstrained quadratic binary optimization." RUTCOR Research Report RRR 10-2006, Rutgers University, 2006/2008. https://users.cecs.anu.edu.au/~pcarr/qpbo/BorosRRR102006.pdf

[2] Kolmogorov, V. "QPBO — Quadratic Pseudo-Boolean Optimization." Software package, 2014. https://github.com/opengm/QPBO. See also: Rother, C. et al. "Optimizing binary MRFs via extended roof duality." CVPR, 2007.

[3] Glover, F., Kochenberger, G. & Du, Y. "Quadratic unconstrained binary optimization problem preprocessing: Theory and empirical analysis." Networks, 70(2), 79–97, 2017. https://dl.acm.org/doi/10.1002/net.21751

[4] Großmann, E., Langedal, K. & Schulz, C. "A Comprehensive Survey of Data Reduction Rules for the Maximum Weighted Independent Set Problem." arXiv:2412.09177, December 2024. https://arxiv.org/abs/2412.09177

[5] Lamm, S. et al. "Exactly Solving the Maximum Weight Independent Set Problem on Large Real-World Graphs." ALENEX 2019. https://epubs.siam.org/doi/10.1137/1.9781611975499.12. See also: Hespe, D. et al. "WeGotYouCovered: The Winning Solver from the PACE 2019 Challenge." 2020.

[6] Großmann, E. et al. "Accelerating Reductions Using Graph Neural Networks for the Maximum Weight Independent Set Problem." Proceedings of ACDA25, SIAM, July 2025. https://doi.org/10.1137/1.9781611978759.12

[7] Quinton, F. A. et al. "Quantum annealing applications, challenges and limitations for optimisation problems compared to classical solvers." Scientific Reports, 15, 96220, 2025. https://www.nature.com/articles/s41598-025-96220-2

[8] Blekos, K. et al. "A review on Quantum Approximate Optimization Algorithm and its variants." Physics Reports, 1068, 1–127, 2024. https://www.sciencedirect.com/science/article/pii/S0370157323003739

[9] George, A. & Liu, J. W. H. "Computer Solution of Large Sparse Positive Definite Systems." Prentice-Hall, 1981. For RCM: Cuthill, E. & McKee, J. "Reducing the bandwidth of sparse symmetric matrices." ACM National Conference, 1969. https://dl.acm.org/doi/10.1145/800195.805928

[10] Newman, M. E. J. & Girvan, M. "Finding and evaluating community structure in networks." Physical Review E, 69, 026113, 2004. https://journals.aps.org/pre/abstract/10.1103/PhysRevE.69.026113

[11] Blondel, V. D. et al. "Fast unfolding of communities in large networks." Journal of Statistical Mechanics, 2008(10), P10008, 2008. https://iopscience.iop.org/article/10.1088/1742-5468/2008/10/P10008

[12] arXiv:2512.18464. "Hierarchical divide and conquer quantum approach to combinatorial optimization problems with tunable reduction." December 2025. https://arxiv.org/abs/2512.18464

[13] Mao, R. et al. "QAOA-MaxCut has barren plateaus for almost all graphs." arXiv:2512.24577, January 2026. https://arxiv.org/abs/2512.24577. See also: Tsvelikhovskiy, B. et al. "Provable avoidance of barren plateaus for GM-QAOA." arXiv:2509.10424, 2025. https://arxiv.org/abs/2509.10424

[14] NASA QuAIL / USRA / University of Delaware. "A Multilevel Approach for Solving Large-Scale QUBO Problems." arXiv:2408.07793, August 2024. https://arxiv.org/abs/2408.07793. See also: Bach, B. et al. "Solving Large-Scale QUBO with Transferred Parameters from Multilevel QAOA." arXiv:2505.11464, May 2025. https://arxiv.org/abs/2505.11464

[15] Şeker, O. et al. "Digital Annealer for quadratic unconstrained binary optimization: A comparative performance analysis." Computers & Operations Research, 147, 105925, 2022. https://www.sciencedirect.com/science/article/pii/S0305054822001861

[16] D-Wave Quantum. "Performance gains in the D-Wave Advantage2 system at the 4,400-qubit scale." D-Wave Whitepaper, May 2025. https://www.dwavequantum.com/media/wakjcpsf/adv2_4400q_whitepaper-1.pdf

[17] Kim, S. et al. "Distributed Quantum Approximate Optimization Algorithm on a Quantum-Centric Supercomputing Architecture." arXiv:2407.20212, 2024/2025. https://arxiv.org/abs/2407.20212

[18] Boros, E. & Hammer, P. L. "A max-flow approach to improved lower bounds for quadratic unconstrained binary optimization (QUBO)." Discrete Optimization, 5(2), 501–529, 2008. https://www.sciencedirect.com/science/article/pii/S1572528607000400

[19] Pelc, M. et al. "Reducing Binary Quadratic Forms for More Scalable Quantum Annealing." Journal of Signal Processing Systems, 2017. https://arxiv.org/abs/1801.09964

---

*End of Part 3 — QUBO Preprocessing, Simplification & Matrix Methods*
*Total scope: 7 questions answered (3.1–3.7), covering what can be done to simplify a problem before handing it to a solver.*