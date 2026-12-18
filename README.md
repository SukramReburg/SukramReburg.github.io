# Markus Gruber — personal research website

This is a static Jekyll site hosted on GitHub Pages.

## Local development

Install the dependencies specified in the Gemfile, then run:

    bundle exec jekyll serve --host 127.0.0.1

The site is available at http://127.0.0.1:4000.

## Research figures

The pages distinguish archived experimental results from new diagnostic calculations. The plotting script regenerates the eight figures and the recorded numerical summary from the sibling research repositories:

    python3 -m pip install numpy matplotlib
    python3 scripts/build_research_figures.py --repos .. --output assets/research

Inputs:

- factor-rotation-model (saved monthly signals and parameter CSV)
- wutis-rnn-vol (archived forecast chart data and simulated trade history)
- wutis_quantum_to_quantum (archived covariance predictions and assets)
- Document (thesis Tables 7, 9 and 11 and the defence presentation; values are transcribed in the plotting script)

The quantum allocation figure reconstructs the continuous minimum-variance portfolio from the archived covariance forecasts. The portrait is a web-optimised version of the existing site photograph.

The thesis and original presentation PDFs are kept under assets/pdf. Each research page links back to its source repository and describes the evaluation limitations.
