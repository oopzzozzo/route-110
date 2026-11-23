+++
title = 'AI 更新 Ubuntu'
date = 2026-11-22T22:16:42+08:00
categories = ['心得']
tags = ['軟體']
+++

我之前更新 Ubuntu 時，有[遇過問題]({{<ref "ptt2/debugging-notes">}})，所以我一直等今天比較有空，才來更新我的桌機。

### 問題
我在 GUI 上按更新，中途會跳出一些選項可以選，大概都是一些「設定檔要複寫、合併或是查看」類的問題。我不知道哪裡選錯，整個畫面就卡在平常問密碼的視窗，說執行 ooo 時缺少 xxx 權限，卻也不讓我打密碼。按 Ctrl + Alt + F3 切 console 無效（應該是因為我最近剛換 65% 鍵盤，不會按 F* 鍵），只好重開機。

重開機時，選 7.0.0-44 安全模式會進到 Kernel Panic 企鵝畫面（我第一次看到）。選 7.0.0-43 則會卡在 initramfs shell，吃不到鍵盤輸入。我用筆電和 Claude 討論一番，問要不要直接 Live USB 解，Claude 說好（幸好我平常有準備一支 Live USB，不用重燒）。

### AI 合作無間
Live USB 可以做什麼呢？可以把 Claude 放在出問題的機器上跑，讓它直接查日誌檔，找到問題幫我修。

於是 UEFI 選 USB 開機之後，選「Try or Install Ubuntu」，進去打開終端下載 Claude 並登入。一切順利，我就跟 Claude 說
```
你現在在 live usb 上，要修這臺電腦。
我把筆電的 session 開 remote control 了，前面的故事你可以直接 claude --remote-control 看。
```

Claude 跟我說它看不到，除非我把這個 session 也開 `/remote-control`。我當然就開給它。結果超猛，它們兩個竟然開始溝通了！

```
桌機：我查完日誌了，ＯＯ在意料中、ＸＸ在預期外，我要把筆電原本的計畫改一下。
筆電：這很棒，我同意！
桌機：做嗎？
我按 Enter，桌機一下就跑完了。
桌機：跑完了，只差拔下 USB reboot，你試試。我已經把狀況跟筆電說了，不然等等 reboot 完我的資料就會不見。
筆電：桌機說事情是ＯＯＯＸＸＸ，你可以拔 USB reboot 了，不行再跟我說。
```

### 結論
我之前設遠端機器時，都只在手上的機器開 Claude，叫它 ssh 到遠端下指令。今天才發現 agent 的厲害，不用自己開 ssh server。
