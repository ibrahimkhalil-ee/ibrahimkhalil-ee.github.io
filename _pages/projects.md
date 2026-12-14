---
layout: portfolio
title: Projects
permalink: /projects/
nav: true
nav_order: 2
eyebrow: Engineering case studies
description: From wafer-pattern prediction to fabricated microdevices, each project documents the engineering question, my contribution and the evidence so far.
---

[Graduate coursework · Cleanroom photos, device measurements and simulations →](/coursework/)

<div class="filters" role="group" aria-label="Filter projects">
<button class="filter-button" data-filter="all" aria-pressed="true">All projects</button>
<button class="filter-button" data-filter="Research" aria-pressed="false">Research</button>
<button class="filter-button" data-filter="Course" aria-pressed="false">Course projects</button>
<button class="filter-button" data-filter="Personal" aria-pressed="false">Personal projects</button>
<span id="project-count" aria-live="polite">{{ site.projects.size }} projects</span>
</div>
{% include grid.liquid count=site.projects.size %}
<script src="{{ '/assets/js/project-filters.js' | relative_url }}" defer></script>
