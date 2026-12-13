---
layout: portfolio
title: Three-inlet microfluidic chip design and fabrication
short: Three-inlet microfluidic chip
permalink: /projects/three-inlet-micromixer/
description: I designed and fabricated a three-inlet chip to mix fluid streams before they reach a common chamber.
summary: Comparing modeled transport and dye flow in a fabricated microfluidic mixer.
eyebrow: Photolithography
field: Photolithography
category: Research
importance: 4
period: 2026 – present
status: Ongoing research
tools: AutoCAD · SU-8 · PDMS · COMSOL
img: /assets/img/microfluidics.svg
alt: Three colored inlet paths joining a serpentine route to a chamber
caption: Conceptual flow diagram. Colors distinguish the inlets and do not represent measured concentration.
---

## The engineering question

An inlet with a shorter flow path can change the mixture entering a chamber. I wanted to separate the effect of channel geometry from the effect of the flow settings.

## My design and process

I drew the photomask in AutoCAD and revised the inlet paths to equalize their lengths. I modeled laminar flow and species transport in COMSOL Multiphysics, then compared concentration profiles at the outlet.

I patterned an SU-8 mold by spin coating, UV exposure and development, then replicated the channels in PDMS. I inspected corners and bends and investigated incomplete development and mold adhesion issues.

## What I verified

I checked the inlet lengths in the layout, fabricated the device and ran dye-flow experiments. I use those observations to assess how well the simulation describes the physical device. Quantitative mixing validation is ongoing.

## Process development relevance

A simulation assumes the intended channel geometry. If a bend does not develop completely, a flow discrepancy can originate in the mold. That makes inspection part of model validation.

[Related device integration work](/projects/bbb-teer/)
