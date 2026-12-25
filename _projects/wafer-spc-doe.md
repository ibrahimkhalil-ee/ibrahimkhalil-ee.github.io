---
layout: portfolio
title: Wafer sampling for oxide metrology
short: Wafer sampling · SPC and DOE
permalink: /projects/wafer-spc-doe/
description: Can fewer thickness measurements identify the same four test wafers? I compared all 511 sampling patterns on a nine-site grid from Iowa State’s MRC cleanroom.
summary: Try 511 site patterns and see how a missed oxide peak changes the choice of test wafers.
eyebrow: Process engineering · Oxide metrology
field: Process control
category: Course
importance: 2.25
period: Fall 2026
status: Independent analysis of team data
tools: Python · SPC · Factorial DOE
img: /assets/img/cymos-field-oxide.jpg
alt: Oxide thickness at eleven boat positions and mean thickness at nine locations on the wafer
caption: Our group measured 99 locations across eleven wafers after wet oxidation. The middle row was the thinnest on every wafer.
---

**[Explore the interactive study →](/wafer-spc-doe.html)**

[Read my CMOS lab report](/cmos-lab.html) · [Open the raw measurements](/cmos-lab.html#page=63)

## Which wafer would you choose?

Our cleanroom group selected four test wafers by their highest measured oxide thickness. I replayed that choice using smaller sets of measurements. Sampling only the corners and center changed one decision, even though the mean absolute error was just 0.56 nm.

[Try slot 8 in the interactive grid](/wafer-spc-doe.html#p4). Add site 8 to the five diagonal sites. The measured peak rises from 304.5 to 306.7 nm, putting this wafer back in the top four.

## When does the shortcut fail?

The eight outer sites captured all eleven peaks on the first load. On two later maps, the center was the only maximum. I would keep all nine readings while testing the smaller plan on additional loads.

## What did I test?

I used a [paired factorial experiment](/wafer-spc-doe.html#p3) to compare site count and geometry on the existing maps. For [statistical process control](/wafer-spc-doe.html#p6), I used a separate public dataset with 21 furnace runs. The [15-run furnace experiment](/wafer-spc-doe.html#p7) is a proposal.

[See the cleanroom fabrication project →](/projects/semiconductor-fabrication/)
