---
layout: default
title: Home
description: Markus Gruber, quantitative credit risk analyst and Head of Algorithmic Trading at WUTIS. Selected research in systematic trading, portfolio optimisation and statistical learning.
---
<section class="shell hero" aria-labelledby="home-title">
  <div class="hero-copy">
    <p class="eyebrow"><span class="dot"></span> Vienna, Austria</p>
    <h1 id="home-title">Markus Gruber<span class="accent">.</span></h1>
    <p class="hero-role">Quantitative modelling &amp; systematic trading</p>
    <p class="hero-intro">I work on credit risk models at Raiffeisen Bank International and lead the Algorithmic Trading Division at WUTIS. My research spans statistical learning, market time series and portfolio optimisation.</p>
    <div class="hero-links">
      <a class="button button-primary" href="#research">Explore my research <span aria-hidden="true">↓</span></a>
      <a class="button button-secondary" href="mailto:markus.gruber@tuval.at">Get in touch <span aria-hidden="true">↗</span></a>
    </div>
  </div>
  <figure class="portrait">
    <img src="{{ '/assets/image/portrait-web.jpg' | relative_url }}" alt="Markus Gruber" width="857" height="1200" fetchpriority="high">
    <figcaption><span>Markus Gruber</span><span>Vienna, AT</span></figcaption>
  </figure>
</section>
<section class="shell affiliation" aria-label="Current roles and education">
  <div><p>Professional</p><strong>Raiffeisen Bank International</strong><span>Quantitative Credit Risk Analyst</span></div>
  <div><p>Research &amp; leadership</p><strong>WUTIS</strong><span>Head of Algorithmic Trading · 20 members</span></div>
  <div><p>Education</p><strong>TU Wien</strong><span>MSc Statistics and Mathematics in Economics</span></div>
</section>

<section id="research" class="shell section">
  <div class="section-header">
    <div><p class="eyebrow">Research</p><h2>Selected projects<span class="accent">.</span></h2></div>
    <p>Research questions, implementations and empirical results.<br class="desktop-break"> Each project links to its original source material.</p>
  </div>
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
      </div>
    </a>
    {% endfor %}
  </div>
</section>

<section id="experience" class="shell section experience-section">
  <div class="section-header">
    <div><p class="eyebrow">Background</p><h2>Experience &amp; education<span class="accent">.</span></h2></div>
    <p>Quantitative modelling in banking, academic research and student-led systematic trading.</p>
  </div>
  <div class="experience-grid">
    <div>
      <h3 class="column-heading">Experience</h3>
      <article class="experience-item">
        <div class="experience-date">Sep 2024 – Present</div>
        <h4>Quantitative Credit Risk Analyst</h4>
        <p class="institution">Raiffeisen Bank International AG</p>
        <p>Portfolio model calibration and monitoring, statistical methods and the production integration of rating engines for reproducible portfolio-wide calculations.</p>
      </article>
      <article class="experience-item">
        <div class="experience-date">Jul 2026 – Present</div>
        <h4>Head of Algorithmic Trading</h4>
        <p class="institution"><a href="{{ '/wutis1.html' | relative_url }}">WUTIS</a></p>
        <p>Lead a division of 20 members across several teams, overseeing systematic trading research, technical projects and recruitment.</p>
        <p class="previous">Previously Senior Associate, Fellow Analyst and Analyst (Mar 2025 – Jun 2026).</p>
      </article>
      <article class="experience-item">
        <div class="experience-date">Sep 2021 – Sep 2024</div>
        <h4>Quantitative Credit Risk Student Support</h4>
        <p class="institution">Raiffeisen Bank International AG</p>
        <p>Migrated recurring analytical workflows from Excel and SAS to reproducible R and SQL processes.</p>
      </article>
    </div>
    <div>
      <h3 class="column-heading">Education</h3>
      <article class="experience-item">
        <div class="experience-date">Oct 2022 – Jan 2025</div>
        <h4>MSc Statistics and Mathematics in Economics</h4>
        <p class="institution">TU Wien · Grade average 1.6 (1 is best)</p>
        <p>Statistical theory and machine learning, econometrics, operations research, dynamical systems and macroeconomics.</p>
        <a class="text-link" href="{{ '/masterthesis.html' | relative_url }}">Master’s thesis <span aria-hidden="true">↗</span></a>
      </article>
      <article class="experience-item">
        <div class="experience-date">Oct 2018 – Sep 2022</div>
        <h4>BSc Statistics and Mathematics in Economics</h4>
        <p class="institution">TU Wien</p>
        <p>Theoretical mathematics and operations research.</p>
      </article>
      <div class="skill-block">
        <h3 class="column-heading">Technical skills</h3>
        <dl>
          <dt>Programming</dt><dd>Python, R, SQL, Git, LaTeX</dd>
          <dt>Methods</dt><dd>Statistical modelling, machine learning, time series analysis, backtesting, portfolio optimisation</dd>
        </dl>
      </div>
    </div>
  </div>
</section>

<section id="contact" class="shell section contact">
  <p class="eyebrow">Contact</p>
  <h2>Let’s talk research<span class="accent">.</span></h2>
  <p>Vienna, Austria</p>
  <div class="contact-links">
    <a href="mailto:markus.gruber@tuval.at">markus.gruber@tuval.at <span aria-hidden="true">↗</span></a>
    <a href="https://github.com/SukramReburg">GitHub <span aria-hidden="true">↗</span></a>
    <a href="https://www.linkedin.com/in/markus-gruber-0a49a575/">LinkedIn <span aria-hidden="true">↗</span></a>
  </div>
</section>
