+++
title = 'Bell Resonance'
date = 2026-12-23T01:20:36+08:00
categories = ['Note']
tags = ['Hardware', 'Software']
+++

### Bell Overtones
Ever since I watched [Joey Brink's "Why do bells sound out of tune?"](https://www.youtube.com/watch?v=msnn4eh1QrU) and [minutephysics' "The Physics Of Dissonance"](https://www.youtube.com/watch?v=tCsl6ZcY9ag), I've wanted to feel the joy of playing a row of bells.

I had some free time recently, so I decided to get an FPGA board to physically model the overtones and resonance of a row of bells.

### Choosing the Board
I asked AI for some FPGA options and picked the PYNQ-Z2. I bought one from Ruten, and I've been happy with it so far.

Besides the logic fabric, the PYNQ-Z2 comes with (32-bit) Arm cores and all kinds of I/O. It can run Linux from a memory card, so things like USB drivers and network settings are easy.

### Signal Processing
After I received the board, I got the memory card flashed and a bunch of cables plugged in. Then I left the Verilog to AI as well. I only had to come up with incremental requirements.
- Take USB MIDI as input. Use a sine wave for the fundamental, with the strongest overtone at a minor third.
- Design an attack, so that notes don't start with a pop.
- Make the resonance switchable from the board.
- *Please don't eat up all my computer's memory when compiling.*
- *I know C++ well, but I'm too lazy to figure out HLS, so just use Verilog.*

### Debugging
We still ran into some silly problems along the way, like
- I bent the jumper cap that sets the power source (when trying to flip the switch next to it), so the board couldn't pick up the power setting and rebooted. I couldn't bend it back, so I had to use a Dupont wire as the jumper instead.
- The [I2S](https://en.wikipedia.org/wiki/I2S) audio output reacted directly to LRCLK edges, without considering the timing difference from BCLK. This caused popping noises.

Since the timing difference depends on the circuit, the bug only showed up on the actual board (and chaos injection is hard when you don't know where the bug is yet). AI was dumber at debugging this than I expected. It just kept flashing different things for me to check by ear, instead of guessing that the pops came from somewhere around the I2S interface.

### Demo
| "Jasmine Flower", bells without resonance | "Jasmine Flower", bells with resonance |
| --- | --- |
| {{< video "jasmine-no-resonance.mp4" >}} | {{< video "jasmine-resonance.mp4" >}} |

### Takeaways
- For the price of a 4 GB Raspberry Pi these days, you can buy two FPGA boards.
- AI is worse at tracking down hardware bugs than I imagined.
- Finished software can go straight to the cloud for others to play with. With hardware, even when the [code](https://github.com/oopzzozzo/pynq-strings-synth) is open source, it isn't as easy to share the excitement of building a new toy.
