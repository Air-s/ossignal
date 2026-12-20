# ZigZagBoi1/V14.00-v14.23-Research

来源: https://github.com/ZigZagBoi1/V14.00-v14.23-Research

---

Open-source PS5 14.00 Kernal R/W V14.00-14.23 jailbreak research. Kernel R/W Is Complete. Clone it and build your own.

## README 摘录

<div align="center">

# PS5 Firmware 14.00 to 14.23 Jailbreak Research

**Open, evidence-graded research toward a tethered PlayStation 5 jailbreak on firmware 14.00 to 14.23.**

WebKit userland exploitation, kernel attack-surface analysis, and a reproducible probe-and-evidence workflow.

[![Firmware](https://img.shields.io/badge/firmware-14.00--14.23-00439C)](findings/state/STATE.md)
[![Milestone](https://img.shields.io/badge/milestone-100%25-brightgreen)](findings/PROGRESS_AUDIT.md)
[![Code exec](https://img.shields.io/badge/code%20exec-proven%20on%20retail%2014.00-brightgreen)](findings/state/STATUS.md)
[![14.00 kernel R/W milestone](https://img.shields.io/badge/14.00%20kernel%20R%2FW%20milestone-100%25-brightgreen)](findings/RETAIL_14_00_KERNEL_RW_2026-12-18.md)
[![Fat PS5](https://img.shields.io/badge/fat%20PS5%20(CFI--1000)-supported-brightgreen)](#fat-ps5-support)
[![POCs](https://img.shields.io/badge/proof--of--concept-writeups-informational)](POCs/)

</div>

---

> [!TIP]
> **New here? Start with the [proof-of-concept writeups in `POCs/`](POCs/) and the [retail 14.00 kernel R/W result](findings/RETAIL_14_00_KERNEL_RW_2026-12-18.md).** Older POCs describe earlier stages and retain their original evidence grades.

## What is in this drop

Legend: **[PROVEN]** demonstrated on a real console, **[ANALYSIS]** designed or decompiled but not yet run on hardware, **[REPORTED]** asserted in notes or external, **[CLOSED]** tested and ruled out.

### Proven on retail hardware

- **[PROVEN] Kernel read/write and ELF proof on retail 14.00.** The integrated `probe730` run reached `P730F hit=1024`, GPU physical write with matching flag readback (`P730G2 match=1`, `P730K verifyOk=1`), and compiled ELF execution (`P730JX CODEEXEC=1`, `VERDICT 79`). The **14.00 kernel R/W demonstration milestone is 100% complete**. See [the local evidence report](findings/RETAIL_14_00_KERNEL_RW_2026-12-18.md) and [integrated source](exploit/motosquid-14.00/).

- **[PROVEN] Fat PS5 (CFI-1000) support.** Launch model consoles hit with two calibration fixes: `winner_anchor=43` (WebKit heap layout differs from slim) and `fdAlign` compensation for `firstDup=17`. Approximately 3 fires after a fresh reboot. See [Fat PS5 Support](#fat-ps5-support) below.

- **[PROVEN] WebKit code execution on retail 14.00.** The chain fired six separate times in one 15 minute window with real `getpid` verdicts (PIDs 91, 92, 175, 79, 80, 157). See [`findings/state/STATUS.md`](findings/state/STATUS.md).
- **[PROVEN] Forged-vtable RIP control on 14.00.** A six-part plant walks oracle to client to self to vtable and returns cleanly through an attacker-planted `CSSFontFaceSet` client vtable slot. 16 clean controlled returns banked, survival jumps from roughly 8% walk-only to roughly 50% with the plant.
- **[PROVEN] In-process arbitrary read on 14.00** via the CSS style-read oracle, used to read live function pointers out of `.data.rel.ro` vtables.
- **[PROVEN] Real syscalls executing from the ROP chain on 14.00:** `shm_open(SHM_ANON)`, `mmap(RW)`, `mmap(PROT_RWX)`, `socket(AF_INET, SOCK_DGRAM)`, `sendto` (confirmed by actual UDP exfil data), `nanosleep`, and a PS5 notification request, all driven from the chain.
- **[PROVEN] KRECON on retail 14.10.** Read-only recon through the ROP pivot read the kernel build string straight out of kernel memory: `r230171/releases/14.10 Sep 28 2026 02:18:33`, with zero kernel R/W used. See [`findings/state/KRECON-14.10-RESULTS.md`](findings/state/KRECON-14.10-RESULTS.md).
- **[PROVEN] Worker-thread hijack for concurrency on 14.00** without `thr_new`: pre-sandbox Worker threads are located and their saved return address is redirected to run a ROP chain on `postMessage`.
- **[PROVEN] Deterministic ~4 KB heap reclaim at a known address** on the 14.00 bench, giving an in-bounds fake `CSSFontFaceSet`.
- **[PROVEN] FontFace UAF foothold:** a 192-byte `ArrayBuffer` reclaims the freed `CSSFontFace`; the engine writes two live heap pointers at `+0x58` and `+0x68` that script reads back. 100% reclaim on a known-good 14.10 board across 10 boots.

### The exploit chain, shipped as runnable code

- The complete WebKit to userland chain lives in [`exploit/`](exploit/) and [`document/en/ps5/`](document/en/ps5/): the FontFace UAF and userland arbitrary read/write in `arw.js`, native-call dispatch in `call.js`, the ROP builder in `rop.js`, the staging allocator in `arena.js`, recon and probes in `boot.js`, and the kernel exploit + ELF loader in `payload.probe730.js`.
- **Per-firmware WebKit gadget offsets, already calibrated** for 13.60, 14.00, and 14.10, with matching heap-geometry calibration files. The loader auto-selects by firmware. Adding a new firmware is one offsets file plus one calibration file.

### The kernel bug arsenal

- **[ANALYSIS] IPMI H5 double-free (lead target):** a disconnect versus connect race over syscall 622 frees a `ConnectRequest` while the connecting thread still holds a raw pointer to it. Full struct layout, zones, an
