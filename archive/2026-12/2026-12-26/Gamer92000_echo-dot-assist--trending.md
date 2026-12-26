# Gamer92000/echo-dot-assist

来源: https://github.com/Gamer92000/echo-dot-assist

---

Turn Amazon Echos (Echo Dot 3, Echo Dot 2, Echo 2) into local Home Assistant voice satellites. Keeps Amazon's mic processing and wake word engine, replaces Alexa with a small C daemon speaking ESPHome or Wyoming. Multiroom music via Music Assistant, Bluetooth speaker and proxy, no cloud.

## README 摘录

# echo-dot-assist

**Turn an old Amazon Echo into a Home Assistant voice satellite that never talks to Amazon.**

The Echo keeps what it is good at: Amazon's microphone processing and wake word engine, so it still hears you across
the room and over its own music. Only Alexa goes. In its place runs `hassmic`, a small daemon that Home Assistant finds
as an ESPHome device, with no YAML and no add-on.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/overview-dark.svg">
  <img alt="Inside the Echo, Amazon's microphones, audio front end and wake word engine stay. hassmic replaces the Alexa client and talks to Home Assistant, Music Assistant and Bluetooth devices. A firewall keeps the Amazon cloud out." src="docs/img/overview-light.svg">
</picture>

> [!CAUTION]
> **Vibecoded, unaudited, your risk.** Code, notes and docs were written by an AI (Claude) in conversation with the
> author, and tried on one Echo of each model. The install unlocks the bootloader and writes the system partition: it
> can brick the Echo. A mistake in the firewall or the updates could leave it online or open on your network. Read
> what you run. No warranty, no support.

## Supported Echos

|    | Echo                         | Model  | Codename                                 | Way in                                           |
|----|------------------------------|--------|------------------------------------------|--------------------------------------------------|
| ✅ | Echo Dot 3rd gen (2018)      | D9N29T | [`donut`](devices/donut/README.md)       | open the case, wires on test pads                |
| ✅ | Echo Dot 2nd gen (2016)      | RS03QR | [`biscuit`](devices/biscuit/README.md)   | micro-USB, no soldering                          |
| ✅ | Echo 2nd gen (2017)          | XC56PY | [`radar`](devices/radar/README.md)       | open the case, solder USB to the amplifier board |
| ✅ | Echo Show 5 1st gen (2019)   | H23K37 | [`checkers`](devices/checkers/README.md) | micro-USB, no soldering; the ring as a band on screen |
| ✅ | Echo Show 8 1st gen (2019)   | C7H6N3 | [`crown`](devices/crown/README.md)       | micro-USB, no soldering; as checkers |
| ✅ | Echo Show 5 2nd gen (2021)   | C76N8S | [`cronos`](devices/cronos/README.md)     | micro-USB, no soldering; as checkers |
| ✅ | Echo Show 8 2nd gen (2021)   | A8H3N2 | [`athena`](devices/athena/README.md)     | micro-USB, no soldering (a serial-port unlock); the ring as a band on screen |
| ✅ | Echo Input (2018)            | C1125P | [`cupcake`](devices/cupcake/README.md)   | micro-USB, no soldering; no speaker (jack or Bluetooth), one LED |
| 🚧 | Echo Dot 5th gen (2022)      | C2N6L4 | [`cannoli`](devices/cannoli/README.md)   | open the case, solder USB to test pads; `firebreak unlock --device cannoli --overlay` roots it with this port on it, nothing to build — not yet run on a Dot in that shape |
| 🚧 | Echo Dot 4th gen (2020)      | B7W64E | [`brownie`](devices/brownie/README.md)   | as the Echo Dot 5: test pads, `firebreak unlock --device brownie --overlay`; the port runs on one Echo Dot 4, put there by that command from stock and set up from a phone into Home Assistant; voice not tried there yet |
| 🚧 | Echo 4th gen (2020)          | L4S3RE | [`laser`](devices/laser/README.md)       | open the case, solder USB to test pads; as the Echo Dot 5: `firebreak unlock --device laser --overlay`, nothing to build; the port runs on one Echo 4 — put there by the route gamer-firebreak had before, and rooted again by this route with the layer on 2026-12-17, from which the port ran and reached Home Assistant; voice not yet asked of the layer's copy, and there is no guided setup; Thread and Zigbee radio |

Each model needs exactly the firmware its page names (`donut`: Fire OS 6574.1 only). A Dot 3 from 2019–2020 (C78MP8) or
with a clock (36EBT3) is another model, and not supported. Every other Echo, and which are being worked on:
[all models](devices/MODELS.md); how to add one: [`devices/`](devices/README.md).
✅ works, tried on one Echo of that model · 🧪 untested: builds and installs on paper, never run on a device · 🚧 works, but manual install only (no guided setup)

> [!IMPORTANT]
> **Getting into the Echo is [R0rt1z2](https://github.com/R0rt1z2)'s work, not this project's.** Every model above
> unlocks with their exploits for MediaTek's chips ([amonet](https://github.com/R0rt1z2/amonet),
> [kamakiri](https://github.com/R0rt1z2/kamakiri), saiyaku), their bootloader payload
> [kaeru](https://github.com/R0rt1z2/kaeru) and TWRP as they ported it to each model, and their XDA threads walk
> through the unlock and root. Without them none of this would run on an Echo.
> The unlock and boot-root you do by hand, as the model's thread says: R0rt1z2 asks that they are never run from an
> installer or a script, so the setup sends you to the thread, waits, and checks the Echo before it goes on.

## What you get

|                                         | Stock Alexa                    | 
