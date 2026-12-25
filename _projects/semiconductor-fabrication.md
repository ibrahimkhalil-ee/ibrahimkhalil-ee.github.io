---
layout: portfolio
title: CMOS fabrication and device testing
short: CMOS cleanroom fabrication
permalink: /projects/semiconductor-fabrication/
description: I worked on a 12-step CyMOS fabrication run in the cleanroom at Iowa State University’s Microelectronics Research Center (MRC), then analyzed the finished devices.
summary: Six mask levels, 99 oxide measurements and a working PMOS transistor at Iowa State’s MRC.
eyebrow: EE 5320 · Microelectronic Fabrication Techniques
field: Cleanroom lab
category: Course
importance: 2.5
period: Fall 2026
status: Team laboratory
tools: Photolithography · Thin films · Electrical testing
img: /assets/img/cymos-mask-6.jpg
alt: Six microscope views of photoresist patterns over aluminum on transistor and logic test structures
caption: Mask 6 inspection in the MRC cleanroom. The resist defines the aluminum that will remain after etching. From my final report, Figure 30.
graphic: /assets/img/cymos-field-oxide.jpg
graphic_alt: Field oxide thickness by furnace slot and a nine-position wafer map averaged over eleven wafers
graphic_caption: I plotted the class measurements by furnace position and by location on the wafer. Each square on the right averages the same site across 11 wafers.
---

[Read the lab report →](/cmos-lab.html) · [Explore the wafer sampling study →](/wafer-spc-doe.html)

## From mask alignment to electrical testing

Our lab team processed eleven 3-inch silicon wafers through six photomask levels. We patterned the well, source and drain regions, opened contacts and defined the aluminum interconnects after electron-beam evaporation. I documented the process in a traveler and compared the thickness and electrical measurements with device models.

## How uniform was the oxide?

I analyzed nine Filmetrics readings per wafer. Across **99 sites**, the field oxide averaged **298.7 nm** with a standard deviation of **5.2 nm**. The mean was close to the 300 nm target, but the individual readings ranged from 286.2 to 308.6 nm.

The gate oxide on a separate test wafer averaged **65.4 nm** across nine sites. The Deal–Grove model predicted 60.2 nm. Including a furnace temperature offset reported by the lab staff brought the prediction to 65.9 nm. That agreement made temperature a plausible explanation for the difference.

## Which devices worked?

I compared four-point probe measurements with the process model and examined the [contact test curves](/assets/img/cymos-contacts.png). Some structures on dies 44 and 54 showed open or rectifying behavior. The linear current–voltage curves on die 64 gave me a better starting point for evaluating a transistor.

For PMOS 33 on die 64, I extracted a **threshold voltage of −1.34 V** from the intercept of a linear fit to the square root of the drain current magnitude. The NMOS device did not turn on over the tested range. I examined the estimated p-well doping as one possible explanation.

<figure>
<a href="/assets/img/cymos-pmos33.png"><img loading="lazy" src="/assets/img/cymos-pmos33.png" alt="Measured PMOS output curves and the fitted transfer curve used to extract the threshold voltage on die 64."></a>
<figcaption>PMOS 33 on die 64. The left panel shows drain current at several gate voltages. The right panel shows my threshold extraction.</figcaption>
</figure>

[First-mask inspection and related coursework →](/coursework/#ee5320)
