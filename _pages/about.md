---
layout: portfolio
title: About
permalink: /
portfolio_home: true
description: Md. Ibrahim Khalil is an Electrical Engineering Ph.D. researcher at Iowa State University working on microfabrication, computational lithography and wafer metrology.
---

{% assign profile = site.data.profile %}
<section class="intro">
<div class="intro-copy">
<p class="kicker">{{ profile.institution }} &nbsp; / &nbsp; {{ profile.location }}</p>
<h1>{{ site.first_name }} {{ site.last_name }}</h1>
<p class="role">{{ profile.role }}</p>
<p class="lead-copy">I fabricate microfluidic chips and thin-film electrodes using photolithography, electron-beam evaporation and sputtering. I also build machine learning models to predict printed patterns and map etch depth across a wafer.</p>
<p class="interest">I’m seeking semiconductor process development internships in lithography, thin films and metrology.</p>
{% include downloads.liquid %}
{% include channels.liquid %}
</div>
<div class="portrait"><img fetchpriority="high" src="{{ profile.photo | relative_url }}" width="740" height="854" alt="{{ site.first_name }} {{ site.last_name }}, {{ profile.institution }}"></div>
</section>
<div class="section-line"><h2>Selected projects</h2><a href="{{ '/projects/' | relative_url }}">All projects <span>→</span></a></div>
{% include grid.liquid count=3 %}

<div class="course-link">
<div><strong>Graduate coursework at Iowa State</strong><p>From the MRC cleanroom to device testing, with a grade of 4.00/4.00 in each of four featured courses.</p></div>
<a href="{{ '/coursework/' | relative_url }}">Explore coursework →</a>
</div>

<div class="lower">
<section>
<h2>At the lab</h2>
<p>I work with Prof. Long Que in the <a href="{{ profile.lab_url }}">{{ profile.lab }}</a> at Iowa State. I use microfluidic devices and electrochemical sensors to study how fabrication choices affect fluid flow and electrical measurements.</p>
<p>Before moving to Iowa, I modeled silicon photonic devices at Florida International University and taught electronics and telecommunications at Chittagong University of Engineering and Technology (CUET).</p>
<a href="{{ '/research/' | relative_url }}">Explore my research →</a>
</section>
<section>
<h2>Recent updates</h2>
{% assign entries = site.news | sort: 'date' | reverse %}
{% for entry in entries limit:4 %}
<div class="update"><time datetime="{{ entry.date | date: '%Y-%m' }}">{{ entry.display_date | default: entry.date | date: "%b %Y" }}</time><div>{{ entry.content | markdownify }}</div></div>
{% endfor %}
</section>
</div>
<div class="section-line"><h2>Selected publications</h2><a href="{{ '/publications/' | relative_url }}">All papers <span>→</span></a></div>
<div class="publications">{% bibliography --query @*[selected=true] %}</div>
