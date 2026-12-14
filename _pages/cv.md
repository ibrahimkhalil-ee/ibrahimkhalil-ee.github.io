---
layout: portfolio
title: CV / Resume
permalink: /cv/
nav: true
nav_order: 7
eyebrow: Education and qualifications
description: My one-page industry résumé focuses on fabrication and semiconductor modeling. The academic CV includes teaching, service and my publication record.
---

{% include downloads.liquid %}

## Education

<div class="cv-entry"><h3>Ph.D. in Electrical Engineering · In progress</h3><p>Iowa State University · Ames, Iowa, USA</p><p class="cv-date">January 2026–present · Advised by Prof. Long Que</p><p>Microelectronics, photonics, and bioelectronics.</p><p><a href="/coursework/">Selected graduate coursework</a> · 4.00/4.00 in each of four courses, including cleanroom fabrication at Iowa State’s Microelectronics Research Center (MRC).</p></div>
<div class="cv-entry"><h3>M.Sc. in Information and Communication Technology</h3><p>Bangladesh University of Engineering and Technology (BUET)</p><p class="cv-date">2019–2023 · Supervised by Dr. Md. Saiful Islam</p><p>Thesis · <em>Optical Properties Prediction of Negative Dispersion-Compensating Photonic Crystal Fiber Using Machine Learning</em></p></div>
<div class="cv-entry"><h3>B.Sc. in Electronics and Telecommunication Engineering</h3><p>Chittagong University of Engineering and Technology (CUET)</p><p class="cv-date">2014–2018 · Supervised by Dr. Nursadul Mamun</p><p>Thesis · <em>Speaker Identification Using Neural Response from the Model of Auditory System</em></p></div>

## Experience

{% for item in site.data.experience %}
<div class="cv-entry"><h3>{{ item.role }}</h3><p>{{ item.employer }} · {{ item.period }}</p></div>
{% endfor %}

[Roles and responsibilities →](/experience/)

## Awards and honors

- **2023** · 2nd Runner-up, Poster Presentation Competition, IICT, BUET.
- **2018** · Dean’s Award, CUET.
- **2016–2017** · Project Show Competition recognition and Best Web Development Project Award, CUET.
- **2015–2018** · Technical Scholarship throughout B.Sc. studies, CUET.

## Leadership and service

- Co-host, Quantum Fest, Florida International University (2025).
- Peer reviewer for ECCE (2023 and 2025 editions).
- Sports and Cultural Secretary, CUET Teachers’ Association (2023–2024 executive committee).
- Former Assistant Provost, Shaheed Tareq Huda Hall, CUET.
