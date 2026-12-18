---
layout: research
order: 2
title: Intraday volatility forecasting
card_title: Intraday volatility · CNN–GRU
description: A convolutional recurrent neural network for forecasting short-horizon equity volatility and investigating trading signals for a volatility-linked ETF.
card_summary: Minute-level SPY and VIXY data, convolutional feature extraction, recurrent forecasting and simulated signal execution.
short_summary: Minute-level forecasts and trading signals.
project_type: WUTIS · Systematic trading
year: "2025"
context: WUTIS summer semester project
contribution: Co-authored model and trading research
tools: Python, TensorFlow/Keras, Optuna, Backtrader, Alpaca
tags: [Python, Deep learning, Time series]
thumbnail: /assets/research/crnn-forecast.png
thumbnail_alt: "Observed intraday volatility and CNN–GRU predictions for one archived session"
permalink: /research/intraday-volatility/
resources:
  - label: GitHub repository
    url: https://github.com/SukramReburg/wutis-rnn-vol
  - label: Co-authored project paper (PDF)
    url: https://github.com/SukramReburg/wutis-rnn-vol/blob/main/source/wutis_crnn.pdf
  - label: Model and evaluation code
    url: https://github.com/SukramReburg/wutis-rnn-vol/tree/main/model
  - label: VIXY fund overview
    url: https://www.proshares.com/our-etfs/strategic/vixy
  - label: Trading and backtest code
    url: https://github.com/SukramReburg/wutis-rnn-vol/tree/main/trader
sections:
  - {id: question, label: Research question}
  - {id: model, label: Forecasting model}
  - {id: results, label: Empirical results}
  - {id: trading, label: Trading prototype}
---
<h2 id="question">Research question</h2>

Short-horizon volatility forecasting can provide inputs for systematic trading in instruments linked to equity-market risk. In this WUTIS team project we investigated whether a convolutional recurrent network could capture intraday volatility dynamics from SPY and VIXY market data. SPY tracks the S&amp;P 500, while VIXY provides exposure to a portfolio of short-term VIX futures.

The co-authored paper also examines trading-time selection and a reinforcement-learning approach. The public implementation contains the forecast pipeline, time-window experiments, a threshold-based trading prototype and an Alpaca paper-trading interface.

<h2 id="model">Forecasting model</h2>

The checked-in configuration uses minute-level data, with historical data collection starting in 2022 and a 60-observation sliding window. The forecast target is the next recorded value of SPY rolling volatility, calculated as the standard deviation of log returns over the previous 60 observations. Feature engineering includes moving averages, RSI, Bollinger bands, MACD, stochastic indicators and volatility.

<div class="stat-row">
  <div><strong>60</strong><span>Observations per input window</span></div>
  <div><strong>31</strong><span>Features per observation</span></div>
  <div><strong>70/10/20</strong><span>Chronological train/validation/test proportions (%)</span></div>
</div>

<div class="flow">
  <div><strong>Market data</strong>Timestamp alignment, feature construction and train-fitted scaling.</div>
  <div><strong>CRNN</strong>Three Conv2D layers (32, 64, 128 filters) with pooling, followed by two GRU layers (128 units each).</div>
  <div><strong>Forecast</strong>Dense regression head for a single volatility estimate, trained with mean squared error.</div>
</div>

The saved Keras model uses convolutional layers to extract local structures from the input window, followed by gated recurrent units (GRUs) to model sequential dependencies. Hyperparameter trials are managed using Optuna. The code fits feature transformations on the training data before applying them to validation and test samples.

<h2 id="results">Empirical results</h2>

The archived forecast visualisation contains 142,825 paired observed and predicted values. The figure below reproduces one contiguous section of the first archived day with at least 300 recorded observations.

<figure>
  <img src="{{ '/assets/research/crnn-forecast.png' | relative_url }}" alt="Observed and predicted volatility samples during 3 October 2024. The model captures some movements but differs in magnitude." loading="lazy">
  <figcaption>Forecast excerpt, 3 October 2024 (UTC). Replotted from the archived prediction-versus-test data. The vertical scale follows the archived visualisation.</figcaption>
</figure>

A separate diagnostic computed from the archive compares the CRNN prediction with a one-minute persistence reference (the previous observed volatility) on 130,173 consecutive-minute pairs.

<div class="table-wrap">
<table aria-label="Forecast diagnostic using consecutive observations">
  <thead><tr><th scope="col">Metric</th><th scope="col">CRNN</th><th scope="col">Persistence</th></tr></thead>
  <tbody><tr><td>Mean absolute error (archived units)</td><td>0.03609</td><td>0.00116</td></tr></tbody>
</table>
</div>

The forecast–observation correlation across all finite archived pairs is approximately 0.65. The persistence comparison illustrates a central difficulty with the chosen target: consecutive 60-minute rolling windows overlap substantially, making the last observed volatility an unusually strong short-horizon reference. The archive alone does not establish a consistently aligned, independent forecast advantage.

<h2 id="trading">Trading prototype</h2>

The trading layer converts changes in predicted volatility into threshold-based long/short signals for VIXY and includes stop-loss logic. It separates the forecast model from an execution interface and provides a Backtrader simulation and an Alpaca paper-trading client. The project paper describes Q-learning and trading-time analysis as broader research directions.

<figure>
  <img src="{{ '/assets/research/crnn-pnl.png' | relative_url }}" alt="Cumulative realized gross P and L in the archived simulated trade log, rising and then declining from a peak." loading="lazy">
  <figcaption>Daily aggregation of matched-fill P&amp;L from the historical simulation log. The backtest code assigns synthetic one-minute timestamps, so the dates shown here are simulation labels.</figcaption>
</figure>

The archived CSV contains 56,098 matched-fill records, aggregating to approximately $31,017 in gross realised P&amp;L. The separate Backtrader analyzer reports $30,184 in net profit and a maximum drawdown of 42.08%. These are reported simulation outputs using different accounting definitions. Matched fills can belong to the same trade, and the backtest does not configure commissions or slippage.

The most meaningful follow-up would be a strictly timestamp-aligned backtest on the original market feed, with a persistence or HAR-style volatility benchmark, transaction costs, execution constraints and independent forward testing.
