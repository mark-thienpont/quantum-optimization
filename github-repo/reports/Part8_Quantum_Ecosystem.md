# Part 8 — The Quantum Optimization Ecosystem

**Quantum & Classical Combinatorial Optimization — Integrated Report Series**

**Author:** Mark Thienpont
**Date:** March 2026
**Scope:** Who is active in quantum optimisation, what have they achieved, and what is genuinely in production — covering the European landscape, consultancy positioning, production reality, Japan's disproportionate role, and maturity timing.

---

## Table of Contents

1. Executive Summary
2. Terminology List
3. Main Text
   - 8A — Landscape and Actors
     - 8A.1 — The European Quantum Optimization Landscape
     - 8A.2 — Consultancies with Confirmed Local Quantum Optimization Engagements
   - 8B — Production Reality
     - 8B.1 — Genuine Production Deployments: Strict Criteria Inventory
     - 8B.2 — Why Most Announcements Remain Pilots, and Japan's Disproportionate Representation
     - 8B.3 — Source of Business Value in Confirmed Production Cases
   - 8C — Maturity and Timing
     - 8C.1 — Analyst Consensus on Broader Commercial Adoption
     - 8C.2 — Honest Maturity Assessment: 2025–2026 vs 2027–2030
4. Reference List

---

## Executive Summary

This report surveys the quantum optimisation ecosystem as of early 2026, focusing on who has actually achieved production deployment versus who remains at the pilot stage, with particular attention to the European landscape relevant to delaware's consulting practice.

The production reality is stark: only about a dozen organisations worldwide run quantum or quantum-inspired applications in genuine production [1, 2]. Every confirmed case solves combinatorial optimisation — scheduling, routing, sequencing, resource allocation — not simulation or machine learning [1]. D-Wave quantum annealing accounts for the majority of true quantum hardware deployments (Ford Otosan, NTT DOCOMO, Pattison Food Group, SavantX/Port of Los Angeles), while Fujitsu Digital Annealer and NEC Vector Annealing dominate the quantum-inspired category (Toyota Tsutsumi, NEC Fielding, Nitori) [1, 2, 3]. Gate-based quantum computing (IBM, IonQ, Rigetti, Google) has zero confirmed production deployments for optimisation [1, 4].

Japan is disproportionately represented among production adopters, reflecting both cultural willingness to adopt emerging technology and strong domestic quantum-inspired vendors [1, 2]. Toshiba SQBM+, despite being the most widely distributed quantum-inspired product (AWS Marketplace, Azure Marketplace, Strangeworks), has no named production reference customer after four years of commercial availability — the widest gap between product readiness and verified adoption in the market [1].

The analyst consensus is cautiously optimistic: McKinsey projects a $28B–$72B quantum technology market by 2035, BCG identifies $450B–$850B economic value by 2040, but Gartner excluded quantum from its 2025 Top 10 Strategic Trends, and IBM's Quantum Readiness Index shows an average global score of only 28/100 [5, 6, 7, 8, 9]. The honest assessment is that quantum-inspired technology is production-ready today for dense combinatorial optimisation, while genuine quantum advantage for broader optimisation remains a 2030+ proposition.

---

## Terminology List

| Term | Definition |
|------|-----------|
| **Production deployment** | An application running in a live business process, making real decisions, not described as pilot/PoC/experiment, with evidence from SEC filing, press release, or independent verification [1]. |
| **Pilot / PoC** | A demonstration, experiment, or proof of concept that does not run in a live operational process [1]. |
| **Quantum Readiness Index** | IBM's assessment of organisational readiness for quantum computing; 2025 global average: 28/100 [9]. |

---

## Main Text

### 8A — Landscape and Actors

#### 8A.1 — The European Quantum Optimization Landscape

The European quantum optimisation landscape varies significantly by country in terms of investment, actors, and strategic emphasis [10, 11, 12, 13].

**France.** France has the strongest quantum computing startup ecosystem in continental Europe. PASQAL (Paris, neutral-atom QPU, $300M+ total funding, 275+ employees) is the leading European quantum hardware company [10]. Atos/Eviden provides the Qaptiva quantum simulation platform and consulting services. Alice & Bob (superconducting cat qubits) focuses on error correction. France's national quantum plan allocated €1.8B over 5 years (2021–2025). For optimisation specifically, PASQAL's MIS solver library has been applied to 5G network deployment, satellite scheduling (Thales), and EV charging planning (EDF) [10, 14].

**Germany.** Germany has the broadest academic quantum optimisation research base. KIT's ProvideQ/QuSol project (BMBF-funded, €1M+ with Infineon) is the most advanced academic meta-solver [15, 16]. Quantagonia (Munich) provides the HybridSolver for MIP-format quantum integration. Fraunhofer institutes (IAO, IAIS, IOSB) run applied quantum projects across industries. The German Aerospace Center (DLR) operates a quantum computing research division. PlanQK (BMWK-funded) provides a marketplace for quantum algorithms. Jülich Supercomputing Centre hosts PASQAL QPUs. Germany's national quantum investment: €3B+ (largest in Europe) [11, 12, 15].

**Belgium.** Belgium's quantum landscape is nascent but growing. imec (Leuven) conducts quantum hardware research. VUB and KU Leuven have academic quantum groups. EnergyVille (Genk) explores quantum applications for energy optimisation. No Belgian company has a confirmed production quantum optimisation deployment. For delaware's positioning: Belgium is a consumer of quantum services rather than a producer, making partnerships with French (PASQAL), German (Quantagonia), and platform vendors (D-Wave, Fujitsu, Toshiba) the natural path [11].

**Netherlands.** QuTech (Delft) is a leading quantum research centre (academic, not applied optimisation). Quantum Inspire provides cloud access to various quantum backends. TNO explores quantum applications for logistics and defence. No confirmed production optimisation deployments [11].

**United Kingdom.** The UK has invested £2.5B+ in its National Quantum Technologies Programme. Quantinuum (Cambridge) is the leading gate-based quantum company globally by hardware quality. Oxford Quantum Circuits provides superconducting QPUs. Riverlane focuses on quantum error correction. For optimisation, the UK is primarily a quantum hardware producer rather than an applied optimisation hub [11, 13].

**Luxembourg.** The Luxembourg National Research Fund (FNR) has small-scale quantum grants. The Luxembourg Institute of Science and Technology (LIST) has emerging quantum interests. Minimal quantum optimisation activity; no confirmed deployments [11].

#### 8A.2 — Consultancies with Confirmed Local Quantum Optimization Engagements

The consultancy landscape for quantum optimisation in Europe distinguishes between firms with confirmed local engagements and those with only global capabilities [1, 7, 12].

**Confirmed local European engagements.** Atos/Eviden (France) has the deepest European quantum practice, with Qaptiva integration services and projects with EDF, Airbus, and Total. T-Systems (Germany) is a confirmed Quantagonia deployment partner with production-deployed HybridSolver capabilities. Adesso (Germany) is another confirmed Quantagonia partner. Reply (Italy/Germany) has a quantum computing practice with published case studies using D-Wave for logistics optimisation.

**Global capabilities, local presence unclear.** Accenture, Deloitte, Capgemini, IBM Consulting, and McKinsey all maintain quantum computing practices globally, but the extent of their local European quantum optimisation engagements (as opposed to strategy advisory) is difficult to verify from public sources [1, 7]. BCG has published extensively on quantum market sizing but disclosed client engagements are primarily in the US and Asia [6].

**delaware's positioning opportunity.** The European quantum optimisation consulting landscape has a clear gap: most consultancies offer quantum strategy advisory or generic PoC development, but few provide the specific combination of (a) deep operations research expertise, (b) practical quantum-inspired solver integration, and (c) honest assessment of where quantum adds genuine value versus classical alternatives. delaware's OR-first positioning — leading with classical optimisation and integrating quantum-inspired technology where it demonstrably improves outcomes — is differentiated from the "quantum-first" positioning of most competitors.

### 8B — Production Reality

#### 8B.1 — Genuine Production Deployments: Strict Criteria Inventory

Applying strict criteria — running in a live business process, making real decisions, evidence from SEC filing/press release/independent verification — yields approximately twelve confirmed production deployments worldwide [1, 2, 3].

**Quantum hardware (D-Wave quantum annealing) — 4 confirmed:**

*Ford Otosan (Turkey):* Vehicle production sequencing for 1,500+ Ford Transit variants. Scheduling time reduced from 30 minutes to under 5 minutes (83% improvement). Confirmed via SEC filing [1, 3].

*NTT DOCOMO (Japan):* Mobile network signal optimisation across 90+ million subscribers. 15% reduction in paging signals; processing reduced from 27 hours to 40 seconds. Confirmed via D-Wave press release and Qubits 2025 conference [1, 3].

*Pattison Food Group (Canada):* Weekly driver scheduling for 500+ delivery drivers. Manual effort reduced from 80 person-hours to ~15 hours (80% reduction). Explicitly labelled "Quantum in Production" [1, 3].

*SavantX / Fenix Marine Services (Port of Los Angeles, USA):* Continuous cargo handling, truck scheduling, and crane operations optimisation. QPU called every ~10 seconds during two shifts daily. Independently verified by Quantum Computing Report. Caveat: classical optimisation may have achieved comparable results [1, 2, 3].

**Quantum-inspired — 4+ confirmed:**

*NEC Fielding (Japan):* Maintenance parts delivery planning across Tokyo. Planning time reduced from 2 hours to 12 minutes. 30% expected cost reduction. NEC Vector Annealing. Operational since October 2022 [1, 2].

*Toyota Motor Corporation, Tsutsumi Plant (Japan):* Production sequencing using Fujitsu Digital Annealer. Confirmed via Fujitsu/Toyota Systems joint press release [1, 2].

*Nitori (Japan):* Last-mile delivery optimisation for Japan's largest home furnishings chain. Fujitsu Digital Annealer. Confirmed via Fujitsu press release January 2024 [1, 17].

*MELCO Investments (Japan):* Stock portfolio optimisation using Fujitsu Digital Annealer. Language strongly implies active production use [1].

**Gate-based quantum — 1 narrow use case:**

*Quantinuum Quantum Origin:* Quantum random number generation for cryptographic seed production. Integrated by Wells Fargo, Honeywell, Fornetix, Keyfactor, and others. NIST SP 800-90B validated April 2025. Not an optimisation deployment [1, 4].

#### 8B.2 — Why Most Announcements Remain Pilots, and Japan's Disproportionate Representation

**Why most announcements remain pilots.** The research identified a pattern where for every confirmed production deployment, there are dozens of high-profile announcements describing pilots or PoCs [1]. Volkswagen's celebrated quantum traffic routing (2019 Lisbon, 9 buses) was explicitly a pilot with no subsequent production deployment [1]. BBVA describes its quantum work as "still in an exploratory phase." CaixaBank's D-Wave PoC was explicitly labelled as working "towards" production [1]. The barriers to production are: (a) QUBO encoding overhead makes most problems worse, not better, than classical formulation (Cross-cutting principle 2), (b) QPU capacity limits practical problem sizes, (c) the hybrid solver's classical components provide most of the value, and (d) enterprise IT integration of quantum workflows is immature [1, 2].

**Japan's disproportionate representation.** Four of the twelve confirmed production deployments are in Japan (NTT DOCOMO, NEC Fielding, Toyota, Nitori), and three of the four use quantum-inspired rather than quantum hardware [1, 2]. Three factors explain Japan's over-representation: (a) cultural factors — Japanese manufacturing's kaizen philosophy favours incremental technology adoption and long-term vendor partnerships, (b) domestic vendor ecosystem — Fujitsu, Toshiba, and NEC are all headquartered in Japan with strong domestic sales relationships, and (c) government support — Japan's quantum strategy explicitly includes quantum-inspired technology as a near-term industrial priority [1, 2].

**Common traits of successful production adopters.** The organisations that crossed from pilot to production share: (1) targeting well-defined combinatorial optimisation problems (not general AI or simulation), (2) using hybrid quantum-classical approaches (not bare QPU), (3) choosing problems where even incremental improvement delivers measurable business value, and (4) having dedicated internal teams with both OR and quantum expertise [1, 2].

#### 8B.3 — Source of Business Value in Confirmed Production Cases

Even in confirmed production deployments, the question of whether business value comes from quantum speedup or other factors remains open [1, 2].

**Speed of implementation.** QUBO formulation is often simpler than building a full MILP model with cuts, heuristics, and decomposition. For organisations without deep OR expertise, the QUBO approach plus D-Wave Hybrid can produce a good-enough solution faster than developing a classical solver pipeline from scratch [1, 2].

**Ease of formulation.** The "encode everything as QUBO penalties" approach, while mathematically suboptimal, is conceptually simpler than formulating tight LP relaxations with problem-specific cuts [1, 2].

**Large-scale combinatorial space exploration.** Quantum-inspired hardware excels at rapidly exploring dense combinatorial spaces. For problems like Toyota's production sequencing (millions of feasible sequences), the hardware's parallel evaluation of candidate solutions provides genuine value [1, 2].

**Not from proven quantum speedup.** The Quantum Computing Report's independent analysis of the Port of Los Angeles deployment cautioned that "classical optimization may have achieved comparable results" [2]. Geißler et al. (2025) showed Gurobi solved all portfolio instances optimally in seconds, while quantum approaches struggled [18]. The honest assessment: current business value comes from deployment speed, formulation simplicity, and combinatorial scale, not from demonstrated quantum computational advantage.

### 8C — Maturity and Timing

#### 8C.1 — Analyst Consensus on Broader Commercial Adoption

The major analyst houses converge on a cautiously optimistic timeline [5, 6, 7, 8, 9].

McKinsey (2025) reported total quantum technology revenue reached $650M–$750M in 2024, expected to surpass $1B in 2025, with a projected $28B–$72B market by 2035 [5]. This was the "first time" McKinsey observed a shift from development to deployment [5].

BCG (2024) identified 100+ active PoCs among Fortune 500 companies worth ~$300M total, projecting $450B–$850B economic value by 2040 [6].

Forrester initially stated gate-based quantum would "remain experimental for 10–15 years" but updated in 2026 to say "practical business uses are likely to emerge by 2030 — much earlier than anticipated" [7].

Gartner (2024–2025) excluded quantum from its Top 10 Strategic Technology Trends for 2025, calling it "not expected to be very actionable in 2024 or the immediate years after" [8].

IBM's Quantum Readiness Index (2025) showed an average global score of 28/100 across 750 C-suite executives, with 61% citing inadequate quantum skills and only 27% expecting their own organisations to use quantum by 2030 [9].

D-Wave reported record Q1 2025 revenue of $15M (509% YoY growth), standing alone among quantum companies with production revenue from end-user applications [3]. Notably, Zapata Computing — a prominent quantum software startup — ceased operations entirely in 2024, underscoring the sector's commercial fragility [1].

#### 8C.2 — Honest Maturity Assessment: 2025–2026 vs 2027–2030

**What is production-ready today (2025–2026).** Quantum-inspired hardware (Fujitsu DA, Toshiba SQBM+) is production-ready for dense QUBO-native combinatorial optimisation. D-Wave hybrid/Stride is production-ready for routing, scheduling, and assignment via structured variables. Classical solvers (Gurobi, CP-SAT) remain the default for constrained optimisation with provable optimality. The practical posture: use classical solvers as the production workhorse, deploy quantum-inspired for large-scale dense QUBO where time-bounded heuristic solutions are acceptable, and monitor quantum developments (Cross-cutting principle 8) [1, 2, 3].

**What requires 2027–2030.** Genuine quantum advantage for practical optimisation beyond crafted benchmarks. Fault-tolerant gate-based quantum optimisation (IBM targets 200 logical qubits by 2029; Quantinuum aims for universal fault tolerance by 2030). Cross-paradigm auto-orchestration maturity. Broader enterprise adoption beyond the ~12 current production deployments [1, 4, 5, 6].

**What requires 2030+.** Thousands of error-corrected logical qubits enabling Grover-based speedups sufficient to overcome the gate-speed disadvantage. Quantum advantage on general constrained optimisation problems (not just QUBO/Ising). The fully autonomous cross-paradigm meta-solver [1, 4].

---

## Reference List

[1] Thienpont, M. "Quantum and Quantum-Inspired Computing in Production: A Comprehensive Inventory of Operationally Deployed Applications." Research compilation, March 2026. Note: This is the author's synthesis document; all specific claims cite original sources below.

[2] Quantum Computing Report. "Quantum Lessons Learned at the Port of Los Angeles." 2023. https://quantumcomputingreport.com/quantum-lessons-learned-at-the-port-of-los-angeles/

[3] D-Wave Quantum. "D-Wave Reports First Quarter 2025 Results." SEC Filing, 2025. https://ir.dwavequantum.com/

[4] Quantinuum. "Quantum Origin Becomes First Software QRNG to Achieve NIST Validation." April 2025. https://www.quantinuum.com/news/quantum-origin-nist-validation

[5] McKinsey & Company. "The Year of Quantum: From concept to reality in 2025." Quantum Technology Monitor, 2025. https://www.mckinsey.com/capabilities/mckinsey-digital/our-insights/quantum-technology-monitor

[6] BCG. "Quantum Computing On Track to Create Up to $850 Billion of Economic Value By 2040." PR Newswire, 2024. https://www.bcg.com/publications/2024/quantum-computing-value-creation

[7] Forrester. "Practical Quantum Computing By 2030 Is Likely." 2026. https://www.forrester.com/

[8] Gartner. "Top 10 Strategic Technology Trends for 2025." 2024. https://www.gartner.com/en/articles/gartner-top-10-strategic-technology-trends-for-2025

[9] IBM. "Quantum Readiness Index 2025." IBM Institute for Business Value, 2025. https://www.ibm.com/thought-leadership/institute-business-value/report/quantum-readiness

[10] PASQAL. "Pasqal Releases 2025 Roadmap." June 2025. https://www.pasqal.com/newsroom/pasqal-releases-2025-roadmap/

[11] European Commission. "Strategic Research and Industry Agenda for Quantum Technologies." Quantum Flagship, 2024. https://qt.eu/

[12] ProvideQ Toolbox. Eichhorn, D. et al. arXiv:2507.07649, July 2025. https://arxiv.org/abs/2507.07649

[13] UK Research and Innovation. "National Quantum Technologies Programme." https://www.ukri.org/what-we-do/our-main-funds-and-areas-of-support/browse-our-areas-of-investment-and-support/quantum-technologies/

[14] PASQAL. "Maximum Independent Set solver library." GitHub. https://github.com/pasqal-io/maximum-independent-set

[15] QuSol Project. KIT, BMBF-funded (2025–2027). https://www.qusol.kit.edu/

[16] Quantagonia. Product documentation. https://www.quantagonia.com

[17] Fujitsu. "Fujitsu works with Nitori Group to optimize last mile deliveries with quantum-inspired technology." January 2024. https://www.fujitsu.com/global/about/resources/news/press-releases/2024/0123-01.html

[18] Geißler, F. et al. "Quantum Portfolio Optimization: An Extensive Benchmark." arXiv:2509.17876, 2025. https://arxiv.org/abs/2509.17876

---

*End of Part 8 — The Quantum Optimization Ecosystem*
*Total scope: 7 questions answered (8A.1–8A.2, 8B.1–8B.3, 8C.1–8C.2), covering who is active, what they have achieved, and what is genuinely in production.*