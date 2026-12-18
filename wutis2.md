---
layout: default
title: Quantitative research
description: Explore the quantitative research portfolio.
permalink: /wutis2.html
---
<section class="shell standalone">
  <a class="back-link" href="{{ '/' | relative_url }}">← Homepage</a>
  <h1>Quantitative research<span class="accent">.</span></h1>
  <p>Explore the documented projects and their original source materials.</p>
  {% assign projects = site.pages | where: "layout", "research" | sort: "order" %}
  <ul>
    {% for project in projects %}<li><a href="{{ project.url | relative_url }}">{{ project.title }}</a></li>{% endfor %}
  </ul>
</section>
