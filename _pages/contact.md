---
layout: portfolio
title: Contact
permalink: /contact/
nav: true
nav_order: 8
eyebrow: Ames, Iowa · USA
description: I welcome conversations about semiconductor engineering internships, microfabrication research and computational lithography.
---

{% assign p = site.data.profile %}
<div class="contact-block">
<h2>{{ site.first_name }} {{ site.last_name }}</h2>
<p>{{ p.role }}<br><a href="{{ p.lab_url }}">{{ p.lab }}</a><br>{{ p.institution }} · {{ p.location }}</p>
<p><a href="mailto:{{ site.data.socials.email }}">{{ site.data.socials.email }}</a><br><a href="mailto:{{ p.personal_email }}">{{ p.personal_email }}</a></p>
{% include channels.liquid %}
{% include downloads.liquid %}
</div>
