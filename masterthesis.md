---
layout: research
order: 4
title: Improving Random Forest models for predicting Credit Risk
card_title: Random forests for credit risk
description: My master’s thesis on modifying random forest classifiers for imbalanced credit risk data, with an emphasis on predictive performance and model complexity.
card_summary: Adaptive sampling, alternative decision-tree split criteria, feature selection and ensemble-size optimisation implemented in the R randomForest framework.
short_summary: Statistical learning and model complexity.
project_type: MSc thesis
year: "2024"
context: TU Wien · Institute of Stochastics and Mathematical Methods in Economics
contribution: Thesis author, method design and implementation
tools: R, C, Fortran, statistical machine learning
tags: [R, Random forests, Credit risk]
thumbnail: /assets/research/thesis-results.png
thumbnail_alt: "Thesis results showing Gini plus MDL AUC of 0.8790 and fewer trees for two optimisation variants"
permalink: /masterthesis.html
resources:
  - label: Full master’s thesis (PDF)
    url: /assets/pdf/Master_thesis_GruberM_06-11-2024.pdf
  - label: Defence presentation (PDF)
    url: /assets/pdf/Presentation%20Defensio.pdf
  - label: GitHub documentation
    url: https://github.com/SukramReburg/Document/tree/main/Improving%20Random%20Forest%20models%20for%20predicting%20Credit%20Risk
  - label: Modified randomForest code
    url: https://github.com/SukramReburg/randomForest/tree/038023d830d7f670c114ab3946cb4cc57eeae0b2
sections:
  - {id: question, label: Research question}
  - {id: methods, label: Methods}
  - {id: results, label: Empirical results}
  - {id: conclusion, label: Conclusion}
---
<h2 id="question">Research question</h2>

Credit risk classification combines an inherently imbalanced outcome with a need for reliable and interpretable model behaviour. My thesis investigated how random forests could be adapted across their modelling pipeline to improve predictive performance, computational efficiency and the ability to tailor training to credit risk applications.

The research uses a credit risk dataset from an SMB portfolio. The thesis was supervised by Univ. Prof. Dipl.-Ing. Dr.techn. Stefan Gerhold and Dr. Arpad Pinter at TU Wien.

<h2 id="methods">Methods</h2>

The implementation extends Breiman and Cutler’s <code>randomForest</code> package in R, including the underlying C and Fortran code. The thesis develops enhancements at several stages of the ensemble construction.

<ul>
  <li><strong>Adaptive SMOTE and outcast detection.</strong> Identify sparse minority observations and study how synthetic oversampling changes the precision–recall trade-off.</li>
  <li><strong>Alternative split criteria.</strong> Evaluate Gini impurity, entropy, minimum description length (MDL) and classification-metric-based criteria, including mixed criteria across individual trees.</li>
  <li><strong>Relief-based feature sampling.</strong> Use nearest-neighbour comparisons to estimate feature relevance and adjust the probability that a variable is considered in a split.</li>
  <li><strong>Joint feature and ensemble-size optimisation.</strong> Iteratively select features and update ensemble size using considerations of tree strength and correlation among trees.</li>
  <li><strong>Weighted voting.</strong> Use local out-of-bag (OOB) accuracy within a proximity-based sample to weight individual tree predictions.</li>
</ul>

<h2 id="results">Empirical results</h2>

<div class="stat-row">
  <div><strong>0.8790</strong><span>Combined Gini and MDL AUC (Table 9)</span></div>
  <div><strong>141</strong><span>Trees after full-reconstruction optimisation</span></div>
  <div><strong>84</strong><span>Features retained from 110 in that variant</span></div>
</div>

<figure>
  <img src="{{ '/assets/research/thesis-results.png' | relative_url }}" alt="AUC of 0.8673 for Gini, 0.8650 for all except recall and 0.8790 for Gini plus MDL, alongside 500, 141 and 147-tree forests." loading="lazy">
  <figcaption>Results reproduced from thesis Table 9 (p. 85), section 6.5 (p. 88) and the defence slides. The split-criterion experiment and tree-count experiment evaluate distinct model variants.</figcaption>
</figure>

<h3>Split criteria</h3>

Using Gini and minimum description length together improved reported AUC from 0.8673 to 0.8790 in this comparison. Combining all criteria except recall achieved 0.8650. MDL required substantial computation, so the subsequent model development retained the Gini criterion.

<h3>Ensemble complexity</h3>

Two iterative ensemble construction variants reduced the tree count from 500 to 141 or 147. Full reconstruction also reduced the feature count from 110 to 84. The subsequent OOB results in Table 11 show the associated trade-off in discrimination.

<div class="table-wrap">
<table aria-label="Ensemble size and accompanying AUC without weighted voting">
  <thead><tr><th scope="col">Model</th><th scope="col">Trees</th><th scope="col">Features</th><th scope="col">OOB AUC</th></tr></thead>
  <tbody>
    <tr><td>Basic random forest</td><td>500</td><td>110</td><td>0.8673</td></tr>
    <tr><td>Reconstruct all</td><td>141</td><td>84</td><td>0.8517</td></tr>
    <tr><td>Add iteratively</td><td>147</td><td>110</td><td>0.8615</td></tr>
  </tbody>
</table>
</div>

The smaller ensembles illustrate how substantial complexity reductions can come with modest losses in predictive discrimination. The full-reconstruction variant reduced the tree count by 71.8%; the iterative-add variant retained a higher AUC.

<h3>Class imbalance</h3>

<figure>
  <img src="{{ '/assets/research/thesis-smote.png' | relative_url }}" alt="Precision decreases as the oversampling factor increases while recall rises from around 0.06 to 0.21." loading="lazy">
  <figcaption>Precision and recall across oversampling factors, reproduced from thesis Table 7 (p. 83). The factor of two achieved the highest AUC in this particular comparison.</figcaption>
</figure>

Adaptive oversampling increased sensitivity to minority cases at the cost of precision. The tested Relief-based feature-sampling configurations did not improve predictive performance on this dataset, and the reported weighted-voting comparisons yielded little change in AUC.

<h2 id="conclusion">Conclusion</h2>

The thesis demonstrates how alternative split criteria and feature/ensemble selection can be incorporated into an established random forest implementation. Its experiments quantify the trade-offs between model discrimination, minority-class recall and model complexity.

Further work includes efficient MDL evaluation, dependence-aware feature selection, imputation under alternative missingness assumptions and broader hyperparameter optimisation. The implementation is limited to the two-class classification problem. The original thesis and defence presentation provide the detailed derivations, experiments and discussion.
