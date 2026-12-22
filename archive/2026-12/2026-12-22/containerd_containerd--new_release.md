# containerd/containerd 发布 v2.4.4

来源: https://github.com/containerd/containerd/releases/tag/v2.4.4

---

Welcome to the v2.4.4 release of containerd!

The fourth patch release for containerd 2.4 contains various fixes and updates including security patches.

### Security Updates

* **containerd**
  * [**CVE-2026-53490**](https://github.com/containerd/containerd/security/advisories/GHSA-f8w3-6xjc-xvf6)
  * [**CVE-2026-156993**](https://github.com/containerd/containerd/security/advisories/GHSA-mg9q-2m7w-vv47)
  * [**CVE-2026-156994**](https://github.com/containerd/containerd/security/advisories/GHSA-pg7v-24wh-2qrv)

### Highlights

#### Container Runtime Interface (CRI)

* Fix data race across concurrent image pulls and reuse HTTP connections when using deprecated registry.mirrors configuration ([#14808](https://github.com/containerd/containerd/pull/14808))
* Fix bug where configured pod_annotations and sandbox annotations were not passed to the sandbox controller ([#14784](https://github.com/containerd/containerd/pull/14784))

#### Image Distribution

* Add sync_fs unpack option to the transfer plugin ([#14788](https://github.com/containerd/containerd/pull/14788))

#### Runtime

* Fix bug where default conf.d imports were not loaded and config dump/migrate ignored missing imports ([#14731](https://github.com/containerd/containerd/pull/14731))
* Fix bug where shim cleanup leaked shim processes and containers ([#14697](https://github.com/containerd/containerd/pull/14697))

Please try out the release binaries and report any issues at https://github.com/containerd/containerd/issues.

### Contributors

* Samuel Karp
* Akihiro Suda
* Maksym Pavlenko
* Chris Henzie
* Derek McGowan
* Jacob Gabrielson
* Phil Estes
* Sebastiaan van Stijn
* ningmingxiao
* suntp

### Changes
<details><summary>39 commits</summary>
<p>

* Prepare release notes for v2.4.4 ([#14846](https://github.com/containerd/containerd/pull/14846))
  * [`b2b9a3603a`](https://github.com/containerd/containerd/commit/b2b9a3603aac731958405b24076839278845d6da) Prepare release notes for v2.4.4
  * [`9212ec8a93`](https://github.com/containerd/containerd/commit/9212ec8a939aaf44c45e3d1c225ce693e56642f9) bump github.com/containerd/callscreen@v0.1.0
  * [`3c9fde0078`](https://github.com/containerd/containerd/commit/3c9fde0078f4250c91f9850aa8efdd5843c95d35) remotes/docker/config: use strconv.FormatBool
  * [`801588ba33`](https://github.com/containerd/containerd/commit/801588ba33294d26b5cf97d7fafb85050e0701dd) Merge commit from fork
  * [`4562759d1a`](https://github.com/containerd/containerd/commit/4562759d1a93e19fb816df964864a10f64ef86f2) client: restrict checkpoint runtime selection
  * [`78bac845c4`](https://github.com/containerd/containerd/commit/78bac845c4da97869f6bef5fbb0ba5c18a6ee637) Merge commit from fork
  * [`9176df5afb`](https://github.com/containerd/containerd/commit/9176df5afb1d9ead9e67cfbb6728f65113be685f) core/unpack: bound layer fetch concurrency
  * [`e1a49f79c5`](https://github.com/containerd/containerd/commit/e1a49f79c54b23fcc6b6ae02c93593d7ad1b7ce2) core/unpack: bound queued layer refere

## README 摘录

![containerd banner light mode](https://raw.githubusercontent.com/cncf/artwork/master/projects/containerd/horizontal/color/containerd-horizontal-color.png#gh-light-mode-only)
![containerd banner dark mode](https://raw.githubusercontent.com/cncf/artwork/master/projects/containerd/horizontal/white/containerd-horizontal-white.png#gh-dark-mode-only)

[![PkgGoDev](https://pkg.go.dev/badge/github.com/containerd/containerd/v2)](https://pkg.go.dev/github.com/containerd/containerd/v2)
[![Build Status](https://github.com/containerd/containerd/actions/workflows/ci.yml/badge.svg?event=merge_group)](https://github.com/containerd/containerd/actions?query=workflow%3ACI+event%3Amerge_group)
[![Nightlies](https://github.com/containerd/containerd/workflows/Nightly/badge.svg)](https://github.com/containerd/containerd/actions?query=workflow%3ANightly)
[![CII Best Practices](https://bestpractices.coreinfrastructure.org/projects/1271/badge)](https://bestpractices.coreinfrastructure.org/projects/1271)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/containerd/containerd/badge)](https://scorecard.dev/viewer/?uri=github.com/containerd/containerd)
[![Check Links](https://github.com/containerd/containerd/actions/workflows/links.yml/badge.svg)](https://github.com/containerd/containerd/actions/workflows/links.yml)

containerd is an industry-standard container runtime with an emphasis on simplicity, robustness, and portability. It is available as a daemon for Linux and Windows, which can manage the complete container lifecycle of its host system: image transfer and storage, container execution and supervision, low-level storage and network attachments, etc.

containerd is a member of CNCF with ['graduated'](https://landscape.cncf.io/?selected=containerd) status.

containerd is designed to be embedded into a larger system, rather than being used directly by developers or end-users.

![architecture](docs/historical/design/architecture.png)

## Announcements

### Now Recruiting

We are a large inclusive OSS project that is welcoming help of any kind shape or form:
* Documentation help is needed to make the product easier to consume and extend.
* We need OSS community outreach/organizing help to get the word out; manage
and create messaging and educational content; and help with social media, community forums/groups, and google groups.
* We are actively inviting new [security advisors](https://github.com/containerd/project/blob/main/GOVERNANCE.md#security-advisors) to join the team.
* New subprojects are being created, core and non-core that could use additional development help.
* Each of the [containerd projects](https://github.com/containerd) has a list of issues currently being worked on or that need help resolving.
  - If the issue has not already been assigned to someone or has not made recent progress, and you are interested, please inquire.
  - If you are interested in starting with a smaller/beginner-level issue, look for issues with an `exp/beginner` tag, for example [containerd/containerd beginner issues.](https://github.com/containerd/containerd/issues?q=is%3Aissue+is%3Aopen+label%3Aexp%2Fbeginner)

## Getting Started

See our documentation on [containerd.io](https://containerd.io):
* [for ops and admins](docs/ops.md)
* [namespaces](docs/namespaces.md)
* [client options](docs/client-opts.md)

To get started contributing to containerd, see [CONTRIBUTING](CONTRIBUTING.md).

If you are interested in trying out containerd see our example at [Getting Started](docs/getting-started.md).

## Nightly builds

There are nightly builds available for download [here](https://github.com/containerd/containerd/actions?query=workflow%3ANightly).
Binaries are generated from `main` branch every night for `Linux` and `Windows`.

Please be aware: nightly builds might have critical bugs, it's not recommended for use in production and no support provided.

## Kubernetes (k8s) CI Dashboard Group

The [k8s CI dashboard group for containerd](https://testgrid.k8s.io/containerd) contains test results regarding
the health of kubernetes when run against main and a number of containerd release branches.

- [containerd-periodics](https://testgrid.k8s.io/containerd-periodic)

## Runtime Requirements

Runtime requirements for containerd are very minimal. Most interactions with
the Linux and Windows container feature sets are handled via [runc](https://github.com/opencontainers/runc) and/or
OS-specific libraries (e.g. [hcsshim](https://github.com/Microsoft/hcsshim) for Microsoft).
The current required version of `runc` is described in [RUNC.md](docs/RUNC.md).

There are specific features
used by containerd core code and snapshotters that will require a minimum kernel
version on Linux. With the understood caveat of distro kernel versioning, a
reasonable starting point for Linux is a minimum 4.x kernel version.

The overlay filesystem snapshotter, used by default, uses features that were
finalized in the 4.x kernel series. If you choose to use bt
