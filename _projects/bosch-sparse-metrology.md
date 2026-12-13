---
layout: portfolio
title: Sparse metrology for Bosch silicon etching
short: Sparse wafer metrology
permalink: /projects/bosch-sparse-metrology/
description: Where should a fab measure etch depth when it has time for only a few measurements per wafer?
summary: Reconstructing an 89-site etch-depth map from a small set of wafer measurements.
eyebrow: Silicon etching
field: Silicon etching
category: Research
importance: 2
period: '2026'
status: Public analysis
tools: Python · Jupyter · Spatial modeling
img: /assets/img/metrology.svg
alt: Wafer map with 89 site means and outlines identifying the standard nine measurement sites
caption: Mean etch depth by site, in µm. Rings mark the standard nine sites. I replotted the site means from my public analysis
  of the Sayyed et al. dataset.
graphic: /assets/img/error.svg
graphic_alt: Lot-averaged RMSE in micrometers for standard nine, learned four and learned nine sites is 0.084, 0.082 and 0.052
  respectively.
graphic_caption: Held-out lot comparison using one estimator. Lower error means closer agreement with the full map.
---

## The engineering question

A sparse measurement pattern can miss changes near the wafer edge. I tested whether choosing different sites could reduce map error without increasing the number of measurements.

## My approach

I built a Python notebook to compare standard, edge-inclusive and learned sampling patterns. I used historical depth maps to model spatial covariance and reconstruct 89 locations from a subset of readings. I also evaluated the information in process signals and optical emission spectra.

I held out entire lots when testing the reconstruction so that neighboring wafers from a test lot could not inform the fitted model.

## What changed at nine sites

Using the same learned-covariance estimator, the lot-averaged root-mean-square error across ten held-out lots was **0.084 µm** for the standard nine sites and **0.052 µm** for nine learned sites. Four learned sites reached **0.082 µm**.

## Manufacturing relevance

The near match between four learned sites and nine standard sites makes site placement worth investigating before adding measurements. This is a retrospective comparison on a public dataset. A production decision would also require checking drift, equipment differences and the cost of missing a bad wafer.

[Open my code and results on GitHub](https://github.com/ibrahimkhalil-ee/bosch-sparse-metrology) · [Dataset by Sayyed et al., Zenodo](https://doi.org/10.5281/zenodo.17122442) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
