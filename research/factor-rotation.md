---
layout: research
order: 1
title: Macro-based factor rotation
card_title: Factor rotation model
description: A monthly allocation framework for US equity style indices using macroeconomic conditions, relative momentum and valuation.
card_summary: Rotating between value, quality and minimum volatility using a principal-component risk indicator and alternative weighting rules.
short_summary: Macro signals and equity style allocation.
project_type: Portfolio research
year: "2025"
context: Independent research prototype
contribution: Model design, backtesting and dashboard
tools: R, data.table, PCA, Shiny
tags: [R, Macroeconomics, Portfolio allocation]
thumbnail: /assets/research/factor-backtest.png
thumbnail_alt: "Cumulative growth of regime allocation, equal-weight styles and MSCI USA"
permalink: /research/factor-rotation/
resources:
  - label: GitHub repository
    url: https://github.com/SukramReburg/factor-rotation-model
  - label: Original Shiny dashboard
    url: https://sukramreburg.shinyapps.io/01_code/
  - label: Allocation and backtest code
    url: https://github.com/SukramReburg/factor-rotation-model/tree/main/01_code
sections:
  - {id: question, label: Research question}
  - {id: methods, label: Model construction}
  - {id: results, label: Historical evaluation}
  - {id: limitations, label: Limitations}
---
<h2 id="question">Research question</h2>

Can macroeconomic regimes, relative price momentum and market valuation inform systematic allocation among the Value, Quality and Minimum Volatility MSCI USA style indices?

The project constructs monthly signals from market and economic data, evaluates alternative portfolio weighting rules and provides an interactive R Shiny dashboard for exploring model specifications and historical behaviour.

<div class="stat-row">
  <div><strong>307</strong><span>Monthly observations, Jan 2000 – Jul 2025</span></div>
  <div><strong>3</strong><span>Equity style indices</span></div>
  <div><strong>4</strong><span>Allocation schemes tested</span></div>
</div>

<h2 id="methods">Model construction</h2>

<div class="flow">
  <div><strong>Macroeconomics</strong>Yield curve, credit spread, unemployment, housing permits, VIX and commodity signals.</div>
  <div><strong>Momentum</strong>Multi-horizon relative index returns, normalised and combined into style scores.</div>
  <div><strong>Valuation</strong>Market earnings yield relative to its expanding historical distribution.</div>
</div>

The macro pillar uses principal component analysis (PCA) on eight standardised indicators. The first principal component is interpreted as a market-risk score and smoothed to obtain a regime signal. Momentum combines one-, three-, six- and twelve-month relative returns. Valuation uses an earnings-yield proxy because style-level earnings data were unavailable.

The composite approach combines macro, momentum and valuation information with alternative allocation rules: discrete winner-take-all, softmax, linear rescaling and a two-regime blend. The regime blend switches between cyclical and defensive base weights; the saved parameter configuration uses the macro trend with a zero threshold and sets both optional tilts to zero.

<div class="table-wrap">
<table aria-label="Archived regime weights">
  <thead><tr><th scope="col">Style</th><th scope="col">Lower risk</th><th scope="col">Higher risk</th></tr></thead>
  <tbody>
    <tr><td>Value</td><td>70%</td><td>5%</td></tr>
    <tr><td>Quality</td><td>25%</td><td>35%</td></tr>
    <tr><td>Minimum volatility</td><td>5%</td><td>60%</td></tr>
  </tbody>
</table>
</div>

<figure>
  <img src="{{ '/assets/research/factor-regimes.png' | relative_url }}" alt="Historical macro risk score and portfolio allocation, showing switches between defensive and cyclical regimes." loading="lazy">
  <figcaption>Macro score and prescribed style weights reconstructed from the repository’s saved monthly inputs and regime parameters. The smoothed trend controls portfolio switching.</figcaption>
</figure>

<h2 id="results">Historical evaluation</h2>

The following reconstruction uses the repository’s stored macro-trend configuration, lagged decision weights and a transaction-cost assumption of five basis points per unit of one-way turnover. Wealth is normalised to one at the end of January 2016, with monthly returns from February 2016 through July 2025.

<figure>
  <img src="{{ '/assets/research/factor-backtest.png' | relative_url }}" alt="Regime allocation follows the equal-weight styles portfolio closely, while the broad MSCI USA benchmark ends higher." loading="lazy">
  <figcaption>Illustrative historical comparison using the archived input data. The broad MSCI USA index and equal-weight style portfolio are included as benchmarks.</figcaption>
</figure>

<div class="table-wrap">
<table aria-label="Reconstructed factor strategy performance over 114 months">
  <thead><tr><th scope="col">Portfolio</th><th scope="col">Annual return</th><th scope="col">Annual volatility</th><th scope="col">Max. drawdown</th></tr></thead>
  <tbody>
    <tr><td>Regime allocation</td><td>11.83%</td><td>15.92%</td><td>−24.99%</td></tr>
    <tr><td>Equal-weight styles</td><td>12.04%</td><td>14.42%</td><td>−23.70%</td></tr>
    <tr><td>MSCI USA</td><td>14.74%</td><td>15.59%</td><td>−25.08%</td></tr>
  </tbody>
</table>
</div>

The saved regime specification underperformed both benchmarks in compound annual return over this period. Its rule-based allocations were relatively stable, with average monthly one-way turnover of 1.71%. The results make a useful starting point for investigating whether macro exposure can be selected more effectively.

<h2 id="limitations">Limitations and further research</h2>

The original macro preprocessing uses full-sample standardisation and PCA, as well as a centred moving average. These transformations use future information. The historical comparison is therefore exploratory despite the chronological cutoff and lagged allocations.

The next step would be expanding or rolling PCA, a causal smoother, point-in-time economic releases and a consistently aligned transaction-cost model. The saved tuning score should also be recalculated with a conventional risk-free-rate and Sharpe-ratio definition.

The underlying model and Shiny implementation are available in the linked repository.
