---
layout: default
title: Research
description: Selected research projects, with methodology, empirical results and source material.
permalink: /research/
---
<section class="shell section research-index">
  <a class="back-link" href="{{ '/' | relative_url }}">← Homepage</a>
  <header class="research-hero">
    <p class="eyebrow">Selected work</p>
    <h1>Research projects<span class="accent">.</span></h1>
    <p class="research-deck">Systematic trading, portfolio optimisation and statistical learning. Each case study includes its methods, results and original source material.</p>
  </header>
  {% assign projects = site.pages | where: "layout", "research" | sort: "order" %}
  <div class="project-grid">
    {% for project in projects %}
    <a class="project-card" href="{{ project.url | relative_url }}">
      <div class="card-chart"><img src="{{ project.thumbnail | relative_url }}" alt="{{ project.thumbnail_alt }}" loading="lazy"></div>
      <div class="project-copy">
        <p class="project-meta">{{ project.project_type }} <span class="sep">/</span> {{ project.year }}</p>
        <h3>{{ project.card_title | default: project.title }} <span aria-hidden="true" class="project-arrow">↗</span></h3>
        <p class="card-summary">{{ project.card_summary }}</p>
        <ul class="tags">{% for tag in project.tags %}<li>{{ tag }}</li>{% endfor %}</ul>
        <span class="card-link">View project <span aria-hidden="true">↗</span></span>
      </div>
    </a>
    {% endfor %}
  </div>
</section>
