# prometheus/prometheus 发布 v3.17.0

来源: https://github.com/prometheus/prometheus/releases/tag/v3.17.0

---


### TL;DR

<img width="1344" height="756" alt="image" src="https://github.com/user-attachments/assets/b6bc79e7-01ce-4c2a-90b9-d653125f5e2f" />
<img width="3200" height="1800" alt="image" src="https://github.com/user-attachments/assets/81880ca2-458b-49fb-ac11-d2755297e8c9" />

### CHANGELOG

- [SECURITY] Build: Bump Go to 1.26.10 (CVE-2026-111943). #20156
- [SECURITY] Dependencies: Bump `golang.org/x/net` to v0.62.0 (CVE-2026-78661 / GO-2026-6860, CVE-2026-97045 / GO-2026-6866). #20211
- [SECURITY] UI: Fix open redirect in the `/graph` compatibility redirect, where `..` segments in the query string were resolved into the redirect target. #20055
- [CHANGE] Kubernetes SD: `__meta_kubernetes_service_loadbalancer_ip` is again populated only from `spec.loadBalancerIP`, reverting the change from 3.15. It is deprecated in favor of `__meta_kubernetes_service_loadbalancer_ips` and will be removed in Prometheus 4.0. #20411
- [CHANGE] OTLP: Deprecate the `otlp-deltatocumulative` feature flag in favor of `otlp-native-delta-ingestion`. #19950
- [CHANGE] PromQL: Reject an empty data label selector in the experimental `info` function. Write `info(v)` instead of `info(v, {})`. #19820
- [CHANGE] Relabel: Validate static `replacement` values for `target_label: __type__` against known OpenMetrics metric types. #20101
- [CHANGE] Rules: Strip reserved `__type__` and `__unit__` schema labels from `Alert.Labels`, `ALERTS`, and `ALERTS_FOR_STATE`, including when explicitly set in alerting rule or group `labels`. #20407
- [FEATURE] API: Add `metadata-default-time-range` feature flag. With it, the series, label names, label values and search endpoints apply a default time range when `start` or `end` is omitted, and return a warning. #20308
- [FEATURE] API: Add a `search_expr` parameter with `AND`, `OR` and `NOT` to the experimental search endpoints. #20460
- [FEATURE] AWS SD: Add MQ role (`mq`) for discovering Amazon MQ brokers. #19750
- [FEATURE] Azure SD: Add `__meta_azure_machine_state` label with the VM power state. It is fetched with one additional subscription-wide request per refresh. #17851
- [FEATURE] Kubernetes SD: Add `__meta_kubernetes_service_loadbalancer_ips` with the comma-separated IPs from `status.loadBalancer.ingress`. #20411
- [FEATURE] PromQL: Accept unquoted Unicode and dotted names by default; `--enable-feature=promql-unquoted-utf8-names` now enables unquoted printing only, while quoted printing remains the default for compatibility with earlier 3.x releases. #20169 #20345
- [FEATURE] PromQL: Add bitwise binary operators `bitand`, `bitor`, and `bitxor`. #19827
- [FEATURE] PromQL: Query native histograms with custom buckets (NHCB) as classic histograms behind `--enable-feature=promql-native-histograms-as-classic`. #18048
- [FEATURE] Relabel: Allow reading and modifying metric metadata via `__type__`, `__unit__`, and `__help__` labels in `metric_relabel_configs` behind `--enable-feature=metadata-relabeling`. Pre-existing use of 

## README 摘录

<h1 align="center" style="border-bottom: none">
    <a href="https://prometheus.io" target="_blank"><img alt="Prometheus" src="/documentation/images/prometheus-logo.svg"></a><br>Prometheus
</h1>

<p align="center">Visit <a href="https://prometheus.io" target="_blank">prometheus.io</a> for the full documentation,
examples and guides.</p>

<div align="center">

[![CI](https://github.com/prometheus/prometheus/actions/workflows/ci.yml/badge.svg)](https://github.com/prometheus/prometheus/actions/workflows/ci.yml)
[![Docker Repository on Quay](https://quay.io/repository/prometheus/prometheus/status)][quay]
[![Docker Pulls](https://img.shields.io/docker/pulls/prom/prometheus.svg?maxAge=604800)][hub]
[![CII Best Practices](https://bestpractices.coreinfrastructure.org/projects/486/badge)](https://bestpractices.coreinfrastructure.org/projects/486)
[![govulncheck](https://github.com/prometheus/prometheus/actions/workflows/govulncheck.yml/badge.svg?event=schedule)](https://github.com/prometheus/prometheus/actions/workflows/govulncheck.yml)
[![OpenSSF Scorecard](https://api.securityscorecards.dev/projects/github.com/prometheus/prometheus/badge)](https://securityscorecards.dev/viewer/?uri=github.com/prometheus/prometheus)
[![CLOMonitor](https://img.shields.io/endpoint?url=https://clomonitor.io/api/projects/cncf/prometheus/badge)](https://clomonitor.io/projects/cncf/prometheus)
[![Fuzzing Status](https://oss-fuzz-build-logs.storage.googleapis.com/badges/prometheus.svg)](https://bugs.chromium.org/p/oss-fuzz/issues/list?sort=-opened&can=1&q=proj:prometheus)

</div>

Prometheus, a [Cloud Native Computing Foundation](https://cncf.io/) project, is a systems and service monitoring system. It collects metrics
from configured targets at given intervals, evaluates rule expressions,
displays the results, and can trigger alerts when specified conditions are observed.

The features that distinguish Prometheus from other metrics and monitoring systems are:

* A **multi-dimensional** data model (time series defined by metric name and set of key/value dimensions)
* PromQL, a **powerful and flexible query language** to leverage this dimensionality
* No dependency on distributed storage; **single server nodes are autonomous**
* An HTTP **pull model** for time series collection
* **Pushing time series** is supported via an intermediary gateway for batch jobs
* Targets are discovered via **service discovery** or **static configuration**
* Multiple modes of **graphing and dashboarding support**
* Support for hierarchical and horizontal **federation**

## Architecture overview

![Architecture overview](documentation/images/architecture.svg)

## Install

There are various ways to install Prometheus.

### Precompiled binaries

Precompiled binaries for released versions are available in the
[*download* section](https://prometheus.io/download/)
on [prometheus.io](https://prometheus.io). Using the latest production release binary
is the recommended way to install Prometheus.
See the [Installing](https://prometheus.io/docs/introduction/install/)
chapter in the documentation for all the details.

### Docker images

Docker images are available on [Quay.io](https://quay.io/repository/prometheus/prometheus) or [Docker Hub](https://hub.docker.com/r/prom/prometheus/).

You can launch a Prometheus container for trying it out with

```bash
docker run --name prometheus -d -p 127.0.0.1:9090:9090 prom/prometheus
```

Prometheus will now be reachable at <http://localhost:9090/>.

### Building from source

To build Prometheus from source code, you need:

* Go: Version specified in [go.mod](./go.mod) or greater.
* NodeJS: Version specified in [.nvmrc](./web/ui/.nvmrc) or greater.
* npm: Version 10 or greater (check with `npm --version` and [here](https://www.npmjs.com/)).

Start by cloning the repository:

```bash
git clone https://github.com/prometheus/prometheus.git
cd prometheus
```

You can use the `go` tool to build and install the `prometheus`
and `promtool` binaries into your `GOPATH`:

```bash
go install github.com/prometheus/prometheus/cmd/...
prometheus --config.file=your_config.yml
```

*However*, when using `go install` to build Prometheus, Prometheus will expect to be able to
read its web assets from local filesystem directories under `web/ui/static`. In order for
these assets to be found, you will have to run Prometheus from the root of the cloned
repository. Note also that this directory does not include the React UI unless it has been
built explicitly using `make assets` or `make build`.

An example of the above configuration file can be found [here.](https://github.com/prometheus/prometheus/blob/main/documentation/examples/prometheus.yml)

You can also build using `make build`, which will compile in the web assets so that
Prometheus can be run from anywhere:

```bash
make build
./prometheus --config.file=your_config.yml
```

The Makefile provides several targets:

* *build*: build the `prometheus` and `promtool` binaries (includes building and c
