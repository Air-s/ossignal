# jonathanmuller/NoModem

来源: https://github.com/jonathanmuller/NoModem

---

LTE on a $5 ESP32-S3: no modem chip, no SIM card. The Wi-Fi radio becomes a software-defined LTE phone with a SoftSIM, real IP, UDP and TCP sockets. Includes a receive-only cell scanner.

## README 摘录

<div align="center">

# NoModem: LTE on a $5 ESP32-S3

**No modem chip. No SIM card. A real mobile network and real data.**

![chip](https://img.shields.io/badge/chip-any_ESP32--S3-blue)
![framework](https://img.shields.io/badge/ESP--IDF-6.1.1-blue)
![10 MHz](https://img.shields.io/badge/10_MHz-working-brightgreen)
![20 MHz](https://img.shields.io/badge/20_MHz-experimental-orange)
![licence](https://img.shields.io/badge/licence-AGPL--3.0-lightgrey)

<img src="docs/img/devkitc-1.jpg" alt="ESP32-S3-DevKitC-1, a simple ESP32-S3 dev board" height="260">&nbsp;&nbsp;&nbsp;<img src="docs/img/s3-board.jpg" alt="Our development board, built around an ESP32-S3-WROOM-1U module" height="260">

<sub><b>Any ESP32-S3 should do.</b> Left: a plain dev kit (photo: Espressif). Right: our own board, built around an
ESP32-S3-WROOM-1U;<br>its extra parts only helped debugging. Tried another board? [Tell us](../../issues/new?template=board-report.yml).</sub>

</div>

## In one minute

An ESP32-S3 normally does Wi-Fi and Bluetooth. This project turns its radio into a **4G LTE phone**:

1. **The radio:** the S3's Wi-Fi radio is used as a software-defined radio (SDR), based on
   [esp-sdr](https://github.com/ESPARGOS/esp-sdr): it reads the **raw I/Q samples** (the radio wave itself, as
   numbers) and, added by this project, plays computed I/Q samples out of the transmitter.
2. **The phone stack:** LTE signal processing and protocols written for the S3, using parts of
   [srsRAN](https://github.com/srsran/srsRAN_4G), the open-source LTE software.
3. **The SIM:** a **SoftSIM**, a profile file instead of a SIM card, run with
   [onomondo-uicc](https://github.com/onomondo/onomondo-uicc).
4. **The result:** a normal ESP-IDF network interface. The board signs in to the mobile network, gets an IP
   address and you use plain UDP and TCP sockets, like on Wi-Fi.

### All you need: an ESP32-S3 and a SoftSIM

The chip itself does everything, so no special board is needed (a dev kit with a USB port is the easiest).
A SoftSIM is a SIM profile as a file, for example from [Monogoto](https://monogoto.io) (the
one we test with) or [Onomondo](https://onomondo.com). No modem, no SIM card, no extra hardware.
The board alone already runs the **cell scanner**, which only listens. Connecting transmits on licensed
frequencies: test lab only ([see below](#connect-to-a-real-network-lab)).

```
lte> scan 1
   MHz   band  PCI  type  width   ports  signal (dB, relative)  SNR (dB)  details
  2140.0    1   37  FDD   10 MHz      2                  -47.8       9.6  PLMN 001/01 TAC 4321 cell 26113
  2145.0    1  211  FDD   10 MHz      2                  -55.2       4.1  no SIB1 (weak?)
crystal: 9617 ppb (cell at 2140.0 MHz, PCI 37), stored
```
<sub>The cell scanner (example values).</sub>

## Try it in 5 minutes

Just the **ESP32-S3** and a USB cable (no SoftSIM needed yet). The scanner has no transmit code
at all (the build checks it). Receiving the broadcast part of LTE, what every phone reads before signing in, is
allowed in most countries; check your local rules.

**1. Flash** from your browser (Chrome or Edge, [flash page](docs/flash/), one click), or build it (the first build takes a while):

```sh
cd apps/cell_scan
idf.py set-target esp32s3
idf.py build flash monitor      # the board's native USB port, often marked "USB"
```

**2. Check the board** (under half a minute, works anywhere: it uses built-in test signals):

```
lte> selftest
selftest: 30 cells, 0 wrong; noise only: 0 phantoms of 10; per burst: search 41 ms, identify 534 ms
```

**3. Scan one band** (about 1.5 minutes; `scan` alone does every band it reaches, about 7 minutes):

```
lte> scan 1
```

You get a table like the one above, and the board's crystal is measured and stored for every firmware
here. Then try `lock 2140.0` for a live signal meter, `xtal` to see the crystal value.

### Tips

<p align="center"><img src="docs/img/s3-antenna.jpg" alt="ESP32-S3 board with a flat wide-band antenna" width="600"><br>
<sub>A scanning setup: the board and a cheap flat wide-band antenna on its antenna connector.</sub></p>

- **Antenna:** a board with an antenna connector (WROOM-1U) and a wide-band antenna, like in the photo, should
  hear more cells than a built-in antenna.
- **Empty table?** Go near a window, try the other bands (`scan 3`, `scan 7`, or `scan` for all), and run
  `selftest`: if it says `0 wrong`, the board is fine and there is just no cell in reach.
- **Live signal:** `lock <MHz>` prints the signal every second: handy to place the antenna.

<details>
<summary><b>Full scan example, JSON lines, signal meter</b></summary>

```
lte> scan
scan: 1840.0 - 1880.0 MHz
scan: cell at 1862.5 MHz PCI 214
scan: crystal 9620 ppb from this cell; offset search now +-15 kHz
scan: 2110.0 - 2200.0 MHz
scan: cell at 2140.0 MHz PCI 37
scan: cell at 2145.0 MHz PCI 211
scan: 2620.0 - 2690.0 MHz
scan: cell at 2655.0 MHz PCI 402
scan: 3005 points (0 not tunable), 4 cells, 455 s

   MHz   band  PCI  type  width   p
