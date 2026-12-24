+++
title = 'Monitoring Distribution Shift'
date = 2025-04-10T21:35:44+08:00
categories = ['Muse']
tags = ['Software', 'Abridged Translation', 'Machine Translation']
+++
### Motivation
I used to work on an e-commerce settlement system. A bug once made us skip the shipping fee on every order picked up at H convenience store.
Naturally, the boss asked, "Shouldn't you be monitoring this in real time?"

So someone set up alerts on 50-something fee items across 10-something countries, comparing the ten-minute average with a week ago.
By the time I left, those hundreds of rules had yet to prove useful...

### Difficulties
H's orders were a small share, so the bug was hard to catch.
| Strategy | Result |
| --- | --- |
| Quartiles of fee per order | No effect |
| Mean fee per order | Drowned out by furniture promotions |
| Number of orders with a fee | Misses fees that are charged, but too low |
| Mean fee per logistics group | Mostly works, but there are too many fee items and groupings to tune by hand |

Without grouping, all that's left is the fee distribution.
| Normal | With the bug |
| --- | --- |
| Mostly 0 TWD | Slightly more 0 TWD orders |
| A peak at 40 TWD from convenience stores | Fewer 40 TWD orders |
| A few high fees | Unchanged |
| ![Shipping fee distribution in Taiwan](distribution-shift_ecommence-shipping-fee.png) | ![Shipping fee distribution in Taiwan with the bug](distribution-shift_ecommence-shipping-fee-bug.png) |

### Learning from Others
E, who worked on recommendation systems, told me this is called "Distribution Shift".

E, "When the input shifts, the model performs poorly. Rolling back doesn't always help."<br>
Me, "How do you monitor it?"<br>
E, "Squash the data into one dimension, cut it into buckets by hand, and watch the counts."<br>
Me, "Are the alert thresholds also set by hand?"<br>
E, "We don't alert on it. We only check it after the model performs poorly."<br>
ML textbooks agree that predictions are easier to monitor than input data.

Distribution shift is a useful concept. Hand-cut buckets are not.

### Implementation
I haven't built this. If you have, please share.
Here is what I would consider.

#### Data Structure
Monitoring data is usually compressed into histograms or estimated percentiles. Some statistics may no longer be accurate after that.

#### Similarity Metric
There are plenty, like KL Divergence and JS Divergence. For shipping fees, I'd want one that
| Requirement | Reason |
| --- | --- |
| Is stable across sample sizes [1] | Small countries shouldn't keep firing alerts |
| Handles unbounded values | Fees can be 5 in one currency and over ten thousand in another |
| Can be asymmetric, ideally with adjustable tails | Sometimes we look for undercharging, sometimes overpaying |

We can also force these properties, but the result is harder to interpret. For example,
- Always use the last 100 samples
- Normalize each country's fees by its history
- Take the logarithm to dampen the right tail

### Where It Fits
Distribution shift suits continuous metrics better, like memory usage across machines.
- The number of machines is fixed, so there's no sample window to choose.
- Values are 0-100%, and usually uncompressed.
- Only a rise matters much.

It fits this better than p90 or top5.<br>
However, it only describes **relative changes**. An auto scaler needs an **absolute metric**, unless you compare against an ideal distribution.
| Usual memory usage | Many machines rise | A few machines spike |
| --- | --- | --- |
| ![Usual memory usage distribution](distribution-shift_machine-memory-usage.png)| ![Memory usage rises on many machines](distribution-shift_machine-memory-usage-right-shift.png) | ![Memory usage spikes on a few machines](distribution-shift_machine-memory-usage-exception.png) |

### Conclusion
Maybe distribution shift can be used in monitoring.

*[1] I haven't finished the article to cite here QQ*
