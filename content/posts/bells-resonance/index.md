+++
title = '共振鈴聲'
date = 2026-12-23T01:20:36+08:00
categories = ['筆記']
tags = ['硬體','軟體']
+++

### 鈴鐺泛音
自從看了 [Joey Brink 的 〈Why do bells sound out of tune?〉](https://www.youtube.com/watch?v=msnn4eh1QrU) 和 [minutephysics 的 〈The Physics Of Dissonance〉](https://www.youtube.com/watch?v=tCsl6ZcY9ag) 影片後，我就一直很想體驗演奏一排鈴鐺的感覺。

最近剛好有空，就決定弄一塊板子來，物理模擬一排鈴鐺的泛音和共振。

### 選料
我請 AI 推薦合適的 FPGA。最後選了 PYNQ-Z2，露天有賣，我目前用起來很滿意。

PYNQ-Z2 除了邏輯電路之外，還自帶 (32bit) arm 核心和各種 I/O 介面。可以插記憶卡跑 linux，所以像是 usb 驅動或是網路設定都很方便。

### 訊號處理
東西買回家、燒完記憶卡、插好一堆線後，寫 verilog 的部分又可以交給 AI 了。我只要負責開需求。
- usb midi 進來，基音用正弦波，最大泛音在小三度。
- 要設計 attack，才不會爆音。
- 共振效果要可以用板子上的開關控制。
- *編譯時請注意不要把電腦記憶體吃光光。*
- *雖然我熟 C++，但懶得搞懂 HLS，所以用 verilog 就好。*

### 除錯
AI 做的過程中，還是有遇到一些蠢問題，像是
- 設定電源的跳線帽被我拗壞（我撥按鍵時撥錯），板子吃不到電源設定就重開。我拗不回來，只好另拿杜邦線跳線。
- 實作 [I2S](https://en.wikipedia.org/wiki/I2S) 輸出音訊時，遇到 LRCLK 訊號緣就直接反應，沒有考慮跟 BCLK 之間的時間差，造成爆音。

因為時間差跟電路有關，所以要真的燒到板子上才會發現（還不知道哪裡有 bug 時，也很難 chaos injection）。這部分 AI 的除錯步驟比我想的笨，就是一再燒不同東西給我人耳檢查，而沒有直接猜到爆音發生在 I2S 介面附近。

### Demo
| 《茉莉花》鈴聲無共振 | 《茉莉花》鈴聲有共振 |
| --- | --- |
| {{< video "jasmine-no-resonance.mp4" >}} | {{< video "jasmine-resonance.mp4" >}} |

### 心得
- 現在買一張 4G 樹莓派的錢，可以買兩張 FPGA。
- AI 查硬體 bug 的能力比我想像的差。
- 軟體做好可以直接丟上雲給別人玩，硬體就算[開源](https://github.com/oopzzozzo/pynq-strings-synth)也不易~炫耀~造福他人。
