+++
title = 'KS-Test 監控分佈推移'
date = 2026-12-24T15:10:37+08:00
categories = ['空想']
tags = ['軟體']
+++

### 問題
我去年還在想[百分位不具代表性的情況下，該如何監控分佈推移]({{<ref "distribution-shift/#難點">}})。結果問 AI 一下就找到 [Kolmogorov–Smirnov test](https://en.wikipedia.org/wiki/Kolmogorov%E2%80%93Smirnov_test) 可以用。

### Kolmogorov-Smirnov test
Kolmogorov-Smirnov test 就是把兩個分佈（可以是理論分佈或實際抽樣）各取累積分佈圖，然後找最大的垂直差距。

以去年的運費監控為例：
| 短收時的運費分佈 | 取累積分佈 |
| --- | --- |
| ![短收時的運費分佈](fee-undercharge-distribution.png) | ![短收時的運費累積分佈](fee-undercharge-cdf.png) |

這樣就算高運費的訂單增加，差距也不會完全抵銷。換作監控均值，短收的部分幾乎會被高運費訂單補回來。
| 運費分佈 | 取累積分佈 |
| --- | --- |
| ![短收且高運費訂單增加時的運費分佈](fee-undercharge-promo-distribution.png) | ![短收且高運費訂單增加時的運費累積分佈](fee-undercharge-promo-cdf.png) |

### 用在機器監控
如[之前所說]({{<ref "distribution-shift/#適用情況">}})，這種分析很適合用在監控固定數量、固定數值範圍的東西。例如：
- 機櫃裡每張 GPU 吃到的 I/O 頻寬。可以直接取最近的讀數和一週前的讀數做比較。
- 回歸測試 1000 個測項，各自花的時間。

| 頻寬使用率分佈 | 取累積分佈 |
| --- | --- |
| ![大量機器頻寬使用率上升的分佈](bandwidth-many-distribution.png) | ![大量機器頻寬使用率上升的累積分佈](bandwidth-many-cdf.png) |

至於要監控少量機器暴漲的話，則可以改看 [Wasserstein distance](https://en.wikipedia.org/wiki/Wasserstein_metric)，也就是兩張累積分佈圖之間的面積。
| 頻寬使用率分佈 | 取累積分佈 |
| --- | --- |
| ![少量機器頻寬使用率暴漲的分佈](bandwidth-few-distribution.png) | ![少量機器頻寬使用率暴漲的累積分佈](bandwidth-few-cdf.png) |
