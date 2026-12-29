# devzeroo/PacketTriage

来源: https://github.com/devzeroo/PacketTriage

---

See what is wrong with your network, from a PCAP. More than 300 signatures for troubleshooting and DFIR, root cause, investigation graph, world map of the traffic, asset inventory, incident timeline, topology and before/after comparison. Runs entirely in your browser.

## README 摘录

<div align="center">

<img src="src/icon.svg" alt="" width="84">

# PacketTriage

### Open a PCAP. See what is wrong. Know what to do next.

**Network troubleshooting and DFIR triage in plain language, running entirely in your browser.**

[![CI](https://github.com/devzeroo/PacketTriage/actions/workflows/ci.yml/badge.svg)](https://github.com/devzeroo/PacketTriage/actions/workflows/ci.yml)
[![Status](https://img.shields.io/badge/status-beta-F59E0B?style=flat-square)](#read-this-first)
[![License](https://img.shields.io/badge/license-AGPL%203.0-0891B2?style=flat-square)](LICENSE)
[![Signatures](https://img.shields.io/badge/signatures-330-31C277?style=flat-square)](#what-it-finds)
[![Languages](https://img.shields.io/badge/UI-English%20%C2%B7%20Portugu%C3%AAs%20%C2%B7%20Espa%C3%B1ol-8B5CF6?style=flat-square)](CONTRIBUTING.md)
[![No upload](https://img.shields.io/badge/your%20capture-never%20uploaded-3F63F0?style=flat-square)](#your-capture-stays-with-you)

### [Open it in your browser: packettriage.com](https://packettriage.com)

Free, nothing to install, no account. Four example captures come built in.

**[See it](#see-it)** · **[Start](#quick-start)** · **[What it does](#what-it-does)** · **[What it finds](#what-it-finds)** · **[Privacy](#your-capture-stays-with-you)** · **[Guides](docs/README.md)** · **[Contribute](#contributing)** · **[FAQ](#faq)**

<br>

<img src="docs/media/traffic-2.gif" alt="Packets flying between clients and servers. Unanswered ones blow up at the gates in the middle, refused ones come back red, slow ones turn pink." width="860">

</div>

---

## Why

Wireshark shows you everything. That is the problem at 2 a.m., when the ERP is down, a change window has just closed and somebody hands you a capture with 300,000 packets.

PacketTriage is the step **before the deep dive** in Wireshark. It reads the whole file, names what is broken, explains it to someone who is not a network specialist, shows the packets that prove it, and gives you the Wireshark filter to check it yourself.

> **10.20.0.30:5432 (postgres) does not answer.** 7 connection attempts from 10.20.1.40, 28 SYNs sent, and nothing came back.
>
> *Opening a connection is like a phone call: one side calls, the other picks up. Here the phone rang and nobody picked up.*
>
> **Do this now:** capture on the server with `tcpdump -ni any host 10.20.1.40 and port 5432`. If the SYN does not arrive there, the problem is on the way in. If it arrives and nothing leaves, it is on the server.

## Read this first

> [!WARNING]
> **PacketTriage is in beta.**
>
> - Every signature has an automated test, but most of those tests use **synthetic traffic**, and only 62 public real captures. [How often it is right](library/ACCURACY.md) has the numbers of each one, with the false alarms and the misses. Real networks are messier. Expect some wrong or missing diagnoses, and please [report them](https://github.com/devzeroo/PacketTriage/issues/new/choose).
> - A diagnosis is a **lead to confirm**, not forensic proof. Each case states how certain it is, what makes it more or less certain in this capture, and brings the filter to check it in Wireshark.
> - Signs of attack are behaviors. Monitoring agents, updaters and CDNs can look the same.
> - It does not capture live traffic. It reads a file you captured.

## See it

<table>
  <tr>
    <td width="50%"><a href="docs/gallery.md"><img src="docs/media/diagnosis.png" alt="Diagnosis tab"></a><br><b>Start with the first case.</b> A strong sign of attack comes first, then the first cause of what is broken. The queue, the reports and the command line follow the same order.</td>
    <td width="50%"><a href="docs/gallery.md"><img src="docs/media/case.png" alt="A case explained"></a><br><b>One case at a time.</b> What to verify, what the packets prove and what is still a hypothesis, and the packet that shows it.</td>
  </tr>
  <tr>
    <td width="50%"><a href="docs/gallery.md"><img src="docs/media/root-cause.png" alt="Root cause of an intrusion"></a><br><b>From the finding to the cause.</b> Each link says what supports it, what speaks against it and why the other causes lost.</td>
    <td width="50%"><a href="docs/gallery.md"><img src="docs/media/incident.png" alt="A correlated incident"></a><br><b>Incidents.</b> The signs of one machine on a time axis, what the story asks for and what else it can be. Synthetic traffic.</td>
  </tr>
  <tr>
    <td width="50%"><a href="docs/gallery.md"><img src="docs/media/graph.png" alt="Investigation graph"></a><br><b>Follow the evidence.</b> Networks, roles, names and findings, and the packets behind each link.</td>
    <td width="50%"><a href="docs/gallery.md"><img src="docs/media/compare.png" alt="Compare tab"></a><br><b>What did the change break?</b> Every service, before and after, with a verdict against your limits.</td>
  </tr>
</table>

Every screen is in the [gallery](docs/gallery.md).

## Documentation

**[packettriage.com/docs](https://packettriage.com/docs/)** explains ev
