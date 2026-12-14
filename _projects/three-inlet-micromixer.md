---
layout: portfolio
title: Three-inlet microfluidic chip design and fabrication
short: Three-inlet microfluidic chip
permalink: /projects/three-inlet-micromixer/
description: I designed and fabricated a three-inlet chip to mix fluid streams before they reach a common chamber.
summary: Comparing modeled transport and dye flow in a fabricated microfluidic mixer.
eyebrow: Photolithography
field: Photolithography
category: Research Course
importance: 4
period: 2026 – present
status: Ongoing research
tools: AutoCAD · SU-8 · PDMS · COMSOL
img: /assets/img/mixer-comsol.png
alt: Three simulated streams enter a curved channel and blend to purple before the parallel lanes.
caption: COMSOL concentration map at 100 seconds. The colors trace the three inlet streams in the model.
graphic: /assets/img/mixer-dye.jpg
graphic_alt: Orange, blue and green dyes meet on the glass slide and fill a dark outlet chamber.
graphic_caption: Dye test from my EE 5310 presentation. Leakage near the first bends obscured the flow path.
---

## The engineering question

An inlet with a shorter flow path can change the mixture entering a chamber. I wanted to separate the effect of channel geometry from the effect of the flow settings.

## My design and process

I drew the photomask in AutoCAD and revised the inlet paths to equalize their lengths. I modeled laminar flow and species transport in COMSOL Multiphysics, then compared concentration profiles at the outlet.

I patterned an SU-8 mold by spin coating, UV exposure and development, then replicated the channels in PDMS. I inspected corners and bends and investigated incomplete development and mold adhesion issues.

## What I verified

For my [EE 5310 presentation](/coursework/#ee5310), I studied a serpentine channel with 22 curved baffles followed by 16 narrow parallel lanes. In the 2D model, equal inlet velocities of 1 mm/s gave a **simulated outlet mixing index of 98.94%** after 100 seconds.

In the [fabricated PDMS chip](/assets/img/mixer-prototype.jpg), the three dyes formed an even dark color at the outlet. A leak around the serpentine obscured the turns, so this test could only show mixing qualitatively. My next step is to check the bond and image the flow through each bend before measuring outlet uniformity.

## Process development relevance

A simulation assumes the intended channel geometry. If a bend does not develop completely, a flow discrepancy can originate in the mold. That makes inspection part of model validation.

[Related device integration work](/projects/bbb-teer/)
