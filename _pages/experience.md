---
layout: portfolio
title: Experience
permalink: /experience/
nav: true
nav_order: 5
eyebrow: Research, teaching and industry
description: My path from telecommunications engineering and university teaching in Bangladesh to photonics and microdevice research in the United States.
---

{% for item in site.data.experience %}
<section class="job"><div>{{ item.period }}<small>{{ item.place }}</small></div>
<div><h2>{{ item.role }}</h2><strong>{{ item.employer }}</strong><p>{{ item.work }}</p>{% if item.link %}<a href="{{ item.link | relative_url }}">{{ item.label }} →</a>{% endif %}</div></section>
{% endfor %}
