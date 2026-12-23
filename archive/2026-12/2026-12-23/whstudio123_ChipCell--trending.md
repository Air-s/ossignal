# whstudio123/ChipCell

来源: https://github.com/whstudio123/ChipCell

---

A single-chip LTE base station on ESP32-S31. One microcontroller authenticates a test SIM and serves a web page to a phone over 4G. Tested on iPhone 16 and vivo S17t in a shielded lab.

## README 摘录

# <img src="docs/figures/chipcell.png" width="64" height="64" align="middle" alt=""> ChipCell

**English** · [简体中文](README.zh-CN.md)

**How small can an LTE base station be if all you want is for one phone to load one web page?**

**We fit it on a single ESP32-S31.** The same chip transmits the LTE signal, authenticates the test SIM and serves the page.

> [!WARNING]
> **RF transmission · Authorized, shielded labs only**
>
> Flashing, power-up or reset can start transmission even without a test subscriber. **A responding phone can keep the board transmitting indefinitely.** Close the RF enclosure and isolate the reference feed before connecting USB. Power off before opening it.
>
> We tested in a controlled, RF-shielded environment. Follow local spectrum regulations, obtain any required authorization and prevent interference with other users.

[Quick start](docs/getting-started.md) · [Test SIM](docs/usim.md) · [Settings](docs/settings.md) · [Architecture](docs/architecture.md) · [Results](docs/results.md) · [Speed Up and Stability](docs/performance.md) · [RC filter](docs/esp32s31-rc-filter.md) · [Roadmap](ROADMAP.md)

<p align="center"><a href="docs/figures/chipcell-iphone-16.jpg"><img src="docs/figures/chipcell-iphone-16.jpg" width="720" alt="ESP32-S31 board beside an iPhone 16 showing LTE in the status bar and “Welcome to ChipCell.” with the ChipCell logo in Safari."></a></p>

**Tested on iPhone 16 and vivo S17t · LTE Band 41 · 2500 MHz · 5 MHz TDD**

In separate shielded tests with Wi-Fi off, both phones registered with ChipCell over LTE and loaded `http://172.16.0.1/` from the ESP32-S31. The default demo serves only this local page. The iPhone 16 pictured above shows the current 660-byte page with the logo in Safari. The vivo S17t loaded the original 166-byte text-only page in its built-in browser.

[vivo S17t photo](docs/figures/chipcell-vivo-s17t.jpg) · [vivo screenshot](docs/figures/vivo-s17t-lte.png) · [Results for both phones](docs/results.md)

## Key contributions

1. **A single-chip LTE base station.** One ESP32-S31 handles radio timing, baseband processing, subscriber authentication and IP traffic for a commercial phone. The demo needs no external SDR or separate core network. [Architecture](docs/architecture.md) · [Phone tests](docs/results.md)
2. **Reverse engineering the ESP32-S31 TX RC filter.** We identified the register pair and mode bit that govern transmit bandwidth, then measured 17 settings in each of two modes. [Register map, analyzer traces and data](docs/esp32s31-rc-filter.md)

[![One ESP32-S31 serves a phone over LTE. CPU1 handles radio timing, CPU0 processes the baseband and lwIP serves the page. The strip shows the ten TDD subframes.](docs/figures/architecture.svg)](docs/figures/architecture.svg)

## How does LTE fit on a microcontroller?

At 16 million complex samples per second, a 5 ms half-frame spans **80,000 IQ samples**. How many actually change when the phone asks for a page?

ChipCell fixes the cell layout and serves one subscriber, so it can prepare most of the waveform in advance. **Downloads got faster when both ends spent less time waiting.** The board uses more subframes to send data, and the phone gets an earlier chance to return TCP acknowledgments. Lookup tables and parallel processing leave more time to meet feedback deadlines.

1. **Replay the predictable parts.** Sync signals, pilots and system information live in [reusable waveform pages](main/replay.c). The schedule repeats every 80 ms. The broadcast channel changes with the frame number, so the firmware selects one of 1,024 variants and overlays just four symbols.
2. **Use a narrow slice of spectrum more often.** Of the cell’s 25 resource blocks, signaling uses three and downlink data uses eight. The S31 [generates the reply](main/rar_tx.c) with a 128-point inverse FFT at 1.92 Msps and interpolates to 16 Msps as it writes to radio memory. With the cache ready and the phone active, subframe 4 in even frames can also carry data, allowing one block every 10 ms.
3. **Encode the difference.** Only 11 input bits can change in a random access response. The S31 combines [one baseline and 11 precomputed masks](main/rar_tx.c) with XOR. For larger downlink data blocks, the firmware expands the masks into a byte lookup table in PSRAM at startup.
4. **Keep the hardware and both cores busy.** The S31 [captures only the scheduled uplink window](main/prach_radio.h). As [BitScrambler](main/iq_pipe.c) unpacks the next IQ group, CPU1 decimates the previous one. CPU0 then decodes the uplink while CPU1 stages the downlink waveform. CPU1 checks for the encoded data just before mixing.
5. **Prepare the next transmission early.** Before reception, the S31 can [stage an ACK and the next uplink grant](main/prach_radio.h) in fast SRAM. Only 136 µs remain to switch buffers after subframe 9. After the last data segment, one extra grant lets the phone return a TCP acknowledgment sooner. The firmware also reserves a receive window for ret
