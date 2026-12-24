+++
title = 'Monitoring Distribution Shift with KS-Test'
date = 2026-12-24T15:10:37+08:00
categories = ['Muse']
tags = ['Software', 'Abridged Translation', 'Machine Translation']
+++

### Problem
Last year I wondered [how to monitor distribution shift when percentiles don't help]({{<ref "distribution-shift/#difficulties">}}). Turns out AI knew the answer: the [Kolmogorov–Smirnov test](https://en.wikipedia.org/wiki/Kolmogorov%E2%80%93Smirnov_test).

### Kolmogorov-Smirnov test
It finds the largest vertical gap between two cumulative distributions, either theoretical or sampled.

Take last year's undercharged shipping fees:
| Distribution | Cumulative |
| --- | --- |
| ![Undercharged shipping fee distribution](fee-undercharge-distribution.png) | ![Cumulative distribution of undercharged shipping fees](fee-undercharge-cdf.png) |

More high-fee orders shrink the gap, but don't close it. The mean, however, would almost recover.
| Distribution | Cumulative |
| --- | --- |
| ![Undercharged shipping fee distribution with more high-fee orders](fee-undercharge-promo-distribution.png) | ![Cumulative distribution of undercharged shipping fees with more high-fee orders](fee-undercharge-promo-cdf.png) |

### Monitoring Machines
As [mentioned before]({{<ref "distribution-shift/#where-it-fits">}}), this works best with a fixed count and value range. For example:
- I/O bandwidth of each GPU in a rack, now vs. a week ago.
- Run time of each of 1000 regression tests.

| Distribution | Cumulative |
| --- | --- |
| ![Bandwidth usage rises on many machines](bandwidth-many-distribution.png) | ![Cumulative distribution when bandwidth usage rises on many machines](bandwidth-many-cdf.png) |

To catch spikes on a few machines, use the [Wasserstein distance](https://en.wikipedia.org/wiki/Wasserstein_metric) instead. It's the area between the two curves.
| Distribution | Cumulative |
| --- | --- |
| ![Bandwidth usage spikes on a few machines](bandwidth-few-distribution.png) | ![Cumulative distribution when bandwidth usage spikes on a few machines](bandwidth-few-cdf.png) |
