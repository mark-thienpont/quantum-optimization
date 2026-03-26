# Quantum & Classical Combinatorial Optimization

**An Integrated Report Series — 61 Questions, 8 Cross-Cutting Principles**

*Author: Mark Thienpont — [delaware](https://www.delaware.pro) | March 2026*

---

## Overview

This repository contains a comprehensive research programme examining the state of the art in quantum and classical combinatorial optimisation as of early 2026. The series covers mathematical foundations, problem formulation, preprocessing, the solver landscape, benchmarking methodology, scaling and decomposition, the ecosystem of actors and production deployments, and communication strategy.

**Start here:** Read the [Global Summary](reports/Global_Summary.md) for the complete picture in one document.

---

## The Eight Cross-Cutting Principles

| # | Principle | Key Part |
|---|-----------|----------|
| 1 | **Sparse QUBO = wrong regime for Ising machines.** Fundamental, not a tuning issue. | [Part 4B](reports/Part4_The_Solver_Landscape.md#4b--quantum-inspired-hardware) |
| 2 | **QUBO encoding destroys exploitable structure.** What makes classical solvers efficient is what QUBO obscures. | [Part 2 §2.2](reports/Part2_Problem_Formulation_Encoding.md#22--structural-information-destroyed-during-qubo-encoding) |
| 3 | **No demonstrated quantum advantage for optimization** (early 2026). | [Part 1 §1.2](reports/Part1_Mathematical_Foundations.md#12--bqp-vs-np-the-complexity-theoretic-relationship) |
| 4 | **Quantum-inspired hardware is the near-term realistic option.** Fujitsu DA, Toshiba SQBM+, NEC VA are production-ready. | [Part 4B](reports/Part4_The_Solver_Landscape.md#4b--quantum-inspired-hardware) |
| 5 | **Structured variable types are the key encoding insight.** The n² explosion disappears. | [Part 2 §2.4](reports/Part2_Problem_Formulation_Encoding.md#24--structured-variable-types-the-setlist-encoding-shift) |
| 6 | **Markowitz portfolio = the reference structural analogy** for dense quadratic objectives. | [Part 2 §2.8](reports/Part2_Problem_Formulation_Encoding.md#28--why-qubo-as-a-universal-interchange-format-is-limiting) |
| 7 | **The formulation–decomposition trade-off is the central barrier.** | [Part 7D](reports/Part7_Scaling_Decomposition.md#7d--scale-out-for-advanced-formulations) |
| 8 | **Design classically, prepare for quantum.** | [Part 9](reports/Part9_Communication_Strategy.md) |

---

## Report Series

### 🏠 [Global Summary](reports/Global_Summary.md)
> Standalone synthesis of all 8 Parts — start here if you read only one document.

### Part Reports

| Part | Title | Questions | Focus |
|------|-------|:---------:|-------|
| [**Part 1**](reports/Part1_Mathematical_Foundations.md) | Mathematical Foundations & Complexity Theory | 6 | Paradigm landscape, BQP vs NP, five barriers to gate-based QO |
| [**Part 2**](reports/Part2_Problem_Formulation_Encoding.md) | Problem Formulation & Encoding | 8 | QUBO as standard, structure destruction, alternatives, structured variables |
| [**Part 3**](reports/Part3_QUBO_Preprocessing.md) | QUBO Preprocessing & Matrix Methods | 7 | Roof duality, graph reductions, variable reordering, practical workflow |
| [**Part 4**](reports/Part4_The_Solver_Landscape.md) | The Solver Landscape | 14 | Classical, quantum-inspired, quantum, multi-paradigm, auto-orchestration |
| [**Part 5**](reports/Part5_Benchmarking_Methodology.md) | Benchmarking Methodology | 7 | Metrics, benchmark design, pitfalls, three missing experiments |
| [**Part 7**](reports/Part7_Scaling_Decomposition.md) | Scaling, Decomposition & Hybrid Architectures | 8 | QUBO decomposition, LNS, fix-and-optimise, PUBO scale-out |
| [**Part 8**](reports/Part8_Quantum_Ecosystem.md) | The Quantum Optimization Ecosystem | 7 | European landscape, production reality, Japan, maturity timing |
| [**Part 9**](reports/Part9_Communication_Strategy.md) | Content, Positioning & Communication Strategy | 5 | Positioning, use case model, abandoned problems, uplift mechanisms |

---

## The Solver Hierarchy (Early 2026)

```
Tier 1  Classical exact solvers (Gurobi, CPLEX)      → constrained, provable optimality
Tier 2  Quantum-inspired (Fujitsu DA, Toshiba SQBM+) → large-scale dense QUBO
Tier 3  D-Wave quantum annealing (hybrid/Stride)     → QUBO/Ising, structured variables
Tier 4  Classical heuristics (SA, PT-ICM)             → universal baseline
Tier 5  Gate-based QAOA/VQE                           → weakest today, strongest long-term bet
```

---

## Production Reality

Only ~12 organisations worldwide run quantum or quantum-inspired applications in genuine production. All solve combinatorial optimisation.

| Organisation | Technology | Result |
|---|---|---|
| Ford Otosan | D-Wave Hybrid | Scheduling: 30 min → 5 min (83% ↓) |
| NTT DOCOMO | D-Wave Hybrid | Network optimisation: 27 hrs → 40 sec |
| Pattison Food Group | D-Wave Hybrid | Driver scheduling: 80 person-hrs → 15 hrs |
| Port of Los Angeles | D-Wave QPU | Continuous cargo optimisation |
| Toyota Tsutsumi | Fujitsu DA | Production sequencing |
| NEC Fielding | NEC VA | Parts delivery: 2 hrs → 12 min |
| Nitori | Fujitsu DA | Last-mile delivery optimisation |

*For the full inventory with evidence assessment, see [Part 8B](reports/Part8_Quantum_Ecosystem.md#8b--production-reality).*

---

## How to Use This Repository

**For readers:** Click any link above to read the report directly on GitHub. GitHub renders the markdown with formatted tables, headings, and clickable links.

**For a polished website version:** This repository includes a [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) configuration for building a professional documentation site with full-text search, dark mode, and navigation sidebar. See [WEBSITE.md](WEBSITE.md) for setup instructions.

**For Word documents:** A Python conversion script is included. See [tools/md_to_docx.py](tools/md_to_docx.py).

---

## License & Citation

This work is © 2026 Mark Thienpont / delaware. All rights reserved.

If citing this work, please reference:
> Thienpont, M. (2026). *Quantum & Classical Combinatorial Optimization: An Integrated Report Series.* delaware consulting.
