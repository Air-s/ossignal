# xzx34/PaperDraw

来源: https://github.com/xzx34/PaperDraw

---

PaperDraw is a harness for drawing the figures and tables of research papers, operated by agents such as Claude Code and Codex

## README 摘录

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/logo-dark.svg">
    <img src="docs/logo-light.svg" height="72" alt="PaperDraw">
  </picture>
  <p>
  <a href="LICENSE"><img alt="License: Apache 2.0" src="https://img.shields.io/badge/License-Apache_2.0-b8472f?style=flat-square&labelColor=2b2f36"></a>
  <a href="requirements.txt"><img alt="Python: 3.10+" src="https://img.shields.io/badge/Python-3.10+-1f5561?style=flat-square&labelColor=2b2f36"></a>
  <a href="interface/claude_code.py"><img alt="Claude Code: supported" src="https://img.shields.io/badge/Claude_Code-supported-8a6d1f?style=flat-square&labelColor=2b2f36"></a>
  <a href="interface/codex.py"><img alt="Codex: supported" src="https://img.shields.io/badge/Codex-supported-5c4b86?style=flat-square&labelColor=2b2f36"></a>
  </p>
  <p><b>English</b> &nbsp;|&nbsp; <a href="README.zh-CN.md">简体中文</a></p>
</div>

PaperDraw is a harness for drawing the figures and tables of research papers, operated by agents such as Claude Code and Codex. It covers Figure 1, experiment figures, experiment tables and the appendix of LaTeX papers. Several models draw the same figure independently, a human picks one, and the pick is refined, proofread and installed in the paper.

<p align="center"><a href="#core-design">Core design</a> &nbsp;|&nbsp; <a href="#workflow">Workflow</a> &nbsp;|&nbsp; <a href="#quick-start">Quick start</a> &nbsp;|&nbsp; <a href="#reference-figures">Reference figures</a> &nbsp;|&nbsp; <a href="#aesthetic-preferences">Aesthetic preferences</a> &nbsp;|&nbsp; <a href="#citation">Citation</a></p>

<p align="center">
  <img src="docs/attention-figure-1.png" width="860" alt="Figure 1 of Attention Is All You Need, redrawn with PaperDraw">
</p>
<p align="center">Example: Figure 1 of <a href="https://arxiv.org/abs/1706.03762">Attention Is All You Need</a>, redrawn from its LaTeX source.<br>The figure was picked from four first versions and received one proofreading and one small revision.</p>

## Core design

<table>
<tr>
<td width="50%" valign="top">

**The main conversation organizes**

It communicates with the author of the paper, assigns tasks, shows the pictures and passes on remarks; the drawing itself is done elsewhere. The figures of a paper often take many rounds of revision, and a lean context helps the main conversation understand the author's requirements accurately throughout.

</td>
<td width="50%" valign="top">

**Each call has a lean context**

Planning, drawing, proofreading and installation are carried out by independent calls, and each call receives only the material its task requires. The artist of a Figure 1 receives the body of the paper, the guide for Figure 1, the reference figures and the author's remarks on the figure.

</td>
</tr>
<tr>
<td width="50%" valign="top">

**Several artists draw independently**

Four artists draw Figure 1 in parallel, and each decides content, composition and colours. The artists can come from different model families, which adds variety to the first versions.

</td>
<td width="50%" valign="top">

**Reference figures set the standard**

Depth of colour, density of layout and refinement of detail are difficult to convey in words alone; reference figures convey them directly. Artists learn the standard and the technique and design their own composition. Experiment figures and tables are designed freely from the conclusion and the data, without references.

</td>
</tr>
<tr>
<td width="50%" valign="top">

**Aesthetic preferences are part of the instructions**

The guides condense the preferences that the author of this project has accumulated over a long period of making figures. They cover colour, typefaces, icons, information density and the AI habits to avoid. Users can adapt them to their own taste.

</td>
<td width="50%" valign="top">

**Aesthetic judgement belongs to a human**

The main conversation shows all first versions; the author compares them side by side and decides which to keep and how to revise it. One proofreading follows the pick and covers factual and technical errors.

</td>
</tr>
<tr>
<td width="50%" valign="top">

**Experiment displays are planned as a set**

The experiment figures and tables of the main text are planned together and then drawn in parallel. Each presents one conclusion and uses the most detailed data available. Chart types, column widths and colours are settled together, so that chart types do not recur in the main text.

</td>
<td width="50%" valign="top">

**Remarks keep their original meaning**

The author's remarks reach the artist as they were meant, and the artist decides on the revision in view of the whole picture. Converting remarks into numbers or fixed rules restricts the artist's design and should be avoided.

</td>
</tr>
</table>

## Workflow

|  | Step | Content |
|:-:|---|---|
| **1** | **Draw&nbsp;Figure&nbsp;1** | Four artists read the body of the paper, decide content and composition, draw at the printed size a
