---
layout: research
order: 3
title: Quantum to Quantum
description: Research into binary portfolio selection and quadratic unconstrained binary optimisation (QUBO) for quantum annealing.
card_summary: A study of discrete minimum-variance portfolio construction, including a classical convex prototype and the path towards a QUBO formulation.
short_summary: Binary allocation and QUBO research.
project_type: WUTIS · Portfolio optimisation
year: "2025–26"
context: WUTIS winter semester team project
contribution: Portfolio optimisation and QUBO research
tools: Python, NumPy, CVXPY, combinatorial optimisation
tags: [QUBO, Quantum annealing, Portfolio risk]
thumbnail: /assets/research/quantum-choices.png
thumbnail_alt: "Risk-ranked feasible four-asset selections based on one archived covariance forecast"
permalink: /research/quantum-to-quantum/
resources:
  - label: GitHub repository
    url: https://github.com/SukramReburg/wutis_quantum_to_quantum
  - label: Optimiser and backtest
    url: https://github.com/SukramReburg/wutis_quantum_to_quantum/tree/main/Optimizer
  - label: Original comparison plot
    url: https://github.com/SukramReburg/wutis_quantum_to_quantum/blob/main/Optimizer/backtest%20results/cumulative_performance_comparison.png
sections:
  - {id: question, label: Research question}
  - {id: qubo, label: Discrete formulation}
  - {id: illustration, label: Numerical illustration}
  - {id: prototype, label: Continuous prototype}
---
<h2 id="question">Research question</h2>

Quantum to Quantum was a WUTIS semester project exploring a portfolio construction framework informed by covariance forecasts from a quantum neural network (QNN). My research focused on the optimisation stage and how the asset allocation problem could be formulated for quantum annealing.

The asset universe comprised 12 instruments across quantum-related equities, global equity and bond ETFs, gold and oil. As the team investigated discrete portfolio selection, the implemented optimiser served as a classical, long-only minimum-variance baseline.

<h2 id="qubo">Discrete formulation</h2>

In a continuous portfolio formulation, a forecast covariance matrix Σ determines portfolio variance. The optimiser solves the following convex quadratic problem for non-negative weights summing to one.

<div class="equation" role="math" aria-label="Minimize w transpose Sigma w, with weights nonnegative and summing to one">
  min&nbsp; w<sup>T</sup>Σw &nbsp;&nbsp; subject to &nbsp; w ≥ 0, &nbsp; 1<sup>T</sup>w = 1
</div>

My area of investigation was the corresponding discrete allocation problem. If exactly <em>k</em> assets are selected with equal weights, each binary variable x<sub>i</sub> indicates whether asset i is included. The budget constraint becomes a cardinality constraint, which can be incorporated into an unconstrained quadratic objective with a penalty.

<div class="equation" role="math" aria-label="Minimize x transpose Sigma x divided by k squared plus lambda times the squared difference between the sum of x and k">
  E(x) = x<sup>T</sup>Σx / k<sup>2</sup> + λ(∑x<sub>i</sub> − k)<sup>2</sup>, &nbsp; x<sub>i</sub> ∈ {0, 1}
</div>

This is one possible QUBO formulation. For a sufficiently large penalty λ, the lowest-energy configurations satisfy the required portfolio size. More complex binary encodings can represent discrete weight levels and additional investment constraints. General QUBO problems are NP-hard, and the number of binary configurations grows exponentially with the number of variables. Quantum annealing is one possible heuristic for searching the resulting energy landscape.

<h2 id="illustration">Numerical illustration</h2>

The figure below is a new, reproducible illustration using the first covariance forecast archived in the project repository. The covariance matrix is reconstructed from its upper triangle and projected onto the positive semidefinite cone following the original implementation. Four equal-weight holdings are selected from the twelve-asset universe.

<div class="stat-row">
  <div><strong>12</strong><span>Assets in the original universe</span></div>
  <div><strong>4,096</strong><span>Binary configurations before the cardinality constraint</span></div>
  <div><strong>495</strong><span>Feasible four-asset selections</span></div>
</div>

<figure>
  <img src="{{ '/assets/research/quantum-choices.png' | relative_url }}" alt="All 495 possible four-asset portfolios ranked by risk, with the largest forecast variance about 15.7 times the minimum." loading="lazy">
  <figcaption>Exact classical enumeration of all cardinality-feasible selections from one archived covariance forecast. Variance is normalised by the minimum feasible variance.</figcaption>
</figure>

In this example, the minimum-variance four-asset selection consists of AMZN, IONQ, NVDA and QUBT under the archived risk forecast. The slice is intended to illustrate the discrete search problem and can be reproduced without quantum hardware.

<h2 id="prototype">Continuous prototype</h2>

The team implemented a CVXPY-based long-only minimum-variance optimiser using weekly covariance forecasts and archived 66 test-window covariance vectors. Expected-return predictions were excluded from the final allocation objective because of their instability.

<figure>
  <img src="{{ '/assets/research/quantum-weights.png' | relative_url }}" alt="Reconstructed continuous optimiser weights for the five largest average holdings across the 66 archived weekly forecasts." loading="lazy">
  <figcaption>Reconstructed long-only minimum-variance allocations for the five largest average holdings, using the same archived covariance forecasts and regularisation as the original prototype. The horizontal axis uses forecast sequence because the archive does not store the corresponding dates.</figcaption>
</figure>

The prototype produced shifting allocations and illustrated how different covariance forecasts influence portfolio construction. The original evaluation needs further work before drawing performance conclusions, including ensuring strictly separated rebalance holding periods, correct forecast-date alignment, turnover costs and a robust benchmark.

The project investigated QUBO and quantum annealing as the next stage. The team did not run the allocation problem on quantum hardware or establish a quantum speedup. A future study could compare exact classical enumeration, classical heuristics and annealing approaches on the same constrained optimisation instances.
