---
layout: portfolio
title: Machine learning for computational lithography
short: Computational lithography
permalink: /projects/computational-lithography/
description: I use mask images and process conditions to predict simulated resist patterns and locate errors along printed
  edges.
summary: How well can a model predict the printed resist pattern on an unfamiliar layout?
eyebrow: Machine learning
field: Machine learning
category: Research Course
importance: 1
period: '2026'
status: Benchmark study
tools: PyTorch · Python · CUDA · HPC
img: /assets/img/lithography.svg
alt: Schematic comparison of rectangular mask features and rounded resist edges
caption: Illustration of edge rounding during pattern transfer. The four-panel figure shows an actual benchmark example.
graphic: /assets/img/lithosim-example.png
graphic_alt: Four panels compare mask, reference resist, model prediction and differences concentrated around feature boundaries.
graphic_caption: LithoSim design 11359 at nominal dose and focus. Open the figure to inspect the boundary errors. Source data
  by He et al. (CC BY-NC 4.0).
---

## The engineering question

A high pixel accuracy can hide mistakes on small features. I wanted to know whether a model that matches a reference pattern on familiar layouts also works on new design families.

## My approach

I started with LithoBench and used LithoSim to evaluate metal and via layouts with and without optical proximity correction (OPC). I trained and evaluated models on GPU hardware and organized the evaluations as batch jobs. I compared the predicted resist with the simulated reference at different doses and focus settings.

I used intersection over union (IoU), the overlap of two feature masks divided by their combined area. A perfect match scores 1. I kept the standard test split separate from the out-of-distribution (OOD) split.

## Benchmark results

| Layout | Test IoU | OOD IoU |
|:---|---:|---:|
| Metal | 0.981 | 0.345 |
| Via | 0.815 | 0.485 |
| OPC metal | 0.963 | 0.512 |
| OPC via | 0.984 | 0.184 |

These are my 512 × 512 LithoSim simulation results. On the standard via test set, pixel accuracy reached 99.7% while IoU was 0.815. The two metrics tell different stories because most pixels are background.

## What I learned

OPC via had the highest standard test IoU and the lowest OOD score. Before using a model to screen new layouts, I would check feature overlap and inspect errors by layout family. These benchmarks do not establish performance on physical wafers.

## Dose and focus in a separate course study

For my [EE 5320 final talk](/coursework/#ee5320), I trained a small model on a CPU using 60 LithoSim designs. I tested five new designs at 33 dose and focus combinations each. The mean IoU was **0.845**. The 165 cases share five layouts, so I use this experiment to study process sensitivity. The table above comes from a separate GPU benchmark.

<figure>
<a href="/assets/img/lithosim-focus.png"><img loading="lazy" src="/assets/img/lithosim-focus.png" alt="IoU heat map by dose and defocus, with lower overlap at the lowest dose."></a>
<figcaption>My course presentation heat map. Each cell averages the five simulated test layouts at one exposure setting.</figcaption>
</figure>

## Data and attribution

[LithoBench](https://github.com/shelljane/lithobench) · [LithoSim, He et al., NeurIPS 2025](https://dw-hongquan.github.io/LithoSim/). The example combines a benchmark mask and reference with my model output and difference map. [LithoSim data license (CC BY-NC 4.0)](https://creativecommons.org/licenses/by-nc/4.0/).
