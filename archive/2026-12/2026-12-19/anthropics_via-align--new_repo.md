# anthropics/via-align

来源: https://github.com/anthropics/via-align

---

Fast search and alignment of protein structures.

## README 摘录

# via-align

> Research artifact. Not maintained and not accepting contributions.

via-align finds and aligns similar protein structures. A **search** finds and ranks the hits of each query; an **alignment** then aligns every hit and gives it a Z-score.

    via-align a.pdb b.cif            # align two structures; a.pdb:B takes chain B alone
    via-align query.pdb folder/      # search a folder of structures, or a database
    via-align folder/                # compare all structures with each other

Files are PDB or mmCIF, plain or .gz; subfolders are read. All hits of the search are listed, best first (the screen shows 50 a query; `--superpose` keeps the best 100). The low end of a list holds many chance hits (How to read a hit). For a shorter list, at once or afterwards:

    via-align query.pdb folder/ -o hits.tsv --min-z 4      # also --min-score X, --max-hits N
    awk -F'\t' 'NR == 1 || $4 >= 8' hits.tsv > strong.tsv   # column 3 is the score, 4 is Z

## Install

- **To build:** Linux with glibc on x86-64 or ARM64, with g++ 11 or later (not clang), make and zlib's headers. Debian, Ubuntu: `apt install g++ make zlib1g-dev`. Fedora, RHEL: `dnf install gcc-c++ make zlib-devel libstdc++-static`. macOS has not been tried.
- **To run:** the program mkdssp 4.3 or later, on the PATH or beside via-align (tested: 4.5 and 4.6). `conda install -c conda-forge dssp` gives 4.6 (keep that environment active). The dssp of Debian 13, Ubuntu 26.04 and MacPorts is new enough but untried, and tables can differ slightly between versions; Ubuntu 24.04's (4.2) is too old.

Then:

    git clone https://github.com/anthropics/via-align.git && cd via-align
    make -j8 install PREFIX=$HOME/.local      # two to three minutes
    export PATH="$HOME/.local/bin:$PATH"      # put this line in ~/.bashrc too
    via-align version                         # is mkdssp found?

- Without PREFIX it goes to /usr/local, which needs root.
- The build fits the processor at hand. For a mixed cluster add `FORMS=all`; all forms print the same tables.
- `make test` checks the build (mkdssp on the PATH). All forms gave the same output with g++ 11.5, 12.4, 13.3 and 14.2 on x86-64 and with 14.2 on ARM64; run it if yours is another version. With g++ 11 its check of the macOS number reader fails, which is harmless on Linux; then run `sh test/run.sh build`. DEPENDENCIES.md lists all versions. `make uninstall PREFIX=...` uninstalls.
- There is no prebuilt program or published conda package. An untried recipe: `conda build -c conda-forge conda/ && conda install -c conda-forge --use-local via-align`

## A worked example

`example/` holds sperm whale myoglobin (PDB 1MBO) and *Ascaris* haemoglobin (1ASH). Work in the folder of the source, or: `cp -r ~/.local/share/via-align/example .`

**1. Are two proteins alike?**

```
$ via-align example/1mbo.cif example/1ash.cif --alignment --superpose superposed
query   target  score      z  score+z  aligned  cover  rmsd  identity  q_len  t_len  q_range  t_range  title
1mbo_A  1ash_A      -  17.45        -      139    91%  2.00      15.1    153    147  3..144   0..146   HEMOGLOBIN (OXY)

  1mbo_A     3 SEGEWQLVLHVWAKVEA----DVAGHGQDILIRLFKSHPETLEKFDRFKHLkTEAEMKAS 58
                     |                   | |     |   |     |       |
  1ash_A     0 ANKTRELCMKSLEHAKVdtsnEARQDGIDLYKHMFENYPPLRKYFKSREEY-TAEDVQND 58
  ...
the superposition is in superposed/1mbo_A+1ash_A.pdb: the query is chain A, the target chain B; ligands, water and hydrogens are left out
note: the fit is on 132 pairs (RMSD 1.67), while the column rmsd is over all aligned pairs; --matrix prints the fit
```

139 residues, 91% of the longer chain, align with an RMSD of 2.0 Angstrom, though only 15% are identical. Z = 17 is a clear match: of chains with different folds, nine pairs in ten stay under 2 (seven in ten if both are mainly helical). A pair needs no search, so its score is `-`. Capitals mark aligned residues, bars identical ones. `--residues` lists the aligned pairs by residue number, and `--matrix` gives the rotation and shift, to move the whole file with its ligands.

**2. Search a folder.** The query's own copy comes first.

```
$ via-align example/1mbo.cif example/
reading example/ (kept for later calls in /home/you/.cache/via-align)
search: 1 query against 2 targets
alignment of the hits
query   target  score      z  score+z  aligned  cover  rmsd  identity  q_len  t_len  q_range  t_range  title
1mbo_A  1mbo_A  38.58  31.61     70.2      153   100%  0.00     100.0    153    153  1..153   1..153   MYOGLOBIN
1mbo_A  1ash_A  27.27  17.45     44.7      139    91%  2.00      15.1    153    147  3..144   0..146   HEMOGLOBIN (OXY)
```

**3. All against all, into a file:** `via-align example/ -o hits.tsv`. To view it: `column -t -s$'\t' hits.tsv | less -S`

AlphaFold DB files need no option; for other models see below.

## How to read a hit

Larger is better for score and z, smaller for rmsd.

**score** asks: are the two chains related? It adds the pair's
