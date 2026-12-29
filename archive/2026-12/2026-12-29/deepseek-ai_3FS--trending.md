# deepseek-ai/3FS

来源: https://github.com/deepseek-ai/3FS

---

A high-performance distributed file system designed to address the challenges of AI training and inference workloads.

## README 摘录

# Fire-Flyer File System (3FS)

[![License](https://img.shields.io/badge/LICENSE-MIT-blue.svg)](LICENSE)
[![Paper](https://img.shields.io/badge/Paper-PDF-b31b1b.svg)](docs/3fs_paper.pdf)

> [!NOTE]
> Compared with `main`, this `vnext` branch adds **erasure coding (EC)** support and a dedicated **[KVCache client](src/client/kvcache/lib/README.md)**. Whereas KVCache was previously stored as regular files, the new client accesses the storage service directly via its chunk API.

The Fire-Flyer File System (3FS) is a high-performance distributed file system designed to address the challenges of AI training and inference workloads. It leverages modern SSDs and RDMA networks to provide a shared storage layer that simplifies development of distributed applications. Key features and benefits of 3FS include:

- Performance and Usability
  - **Disaggregated Architecture**: Combines the throughput of thousands of SSDs and the network bandwidth of hundreds of storage nodes, enabling applications to access storage resources in a locality-oblivious manner.
  - **Strong Consistency**: Implements Chain Replication with Apportioned Queries (CRAQ) for strong consistency, making application code simple and easy to reason about.
  - **File Interfaces**: Develops stateless metadata services backed by a transactional key-value store (e.g., FoundationDB). The file interface is well known and used everywhere. There is no need to learn a new storage API.
  - **High-Performance I/O Interfaces**: Provides FUSE and USRBIO (user-space ring-based I/O) interfaces, as well as native filesystem and blob clients for applications that need direct access without a FUSE mount.

- Diverse Workloads
  - **Data Preparation**: Organizes outputs of data analytics pipelines into hierarchical directory structures and manages a large volume of intermediate outputs efficiently.
  - **Dataloaders**: Eliminates the need for prefetching or shuffling datasets by enabling random access to training samples across compute nodes.
  - **Checkpointing**: Supports high-throughput parallel checkpointing for large-scale training.
  - **KVCache for Inference**: Provides a cost-effective alternative to DRAM-based caching, offering high throughput and significantly larger capacity.

<p align="center">
  <img src="docs/images/3fs_architecture.png" alt="3FS Architecture" width="600">
</p>

## Documentation

* [3FS Paper (PDF)](docs/3fs_paper.pdf)
* [Native Filesystem Client](src/client/fs/README.md)
* [Python USRBIO and FUSE I/O Bindings](src/lib/py/README.md)
* [KVCache Client SDK](src/client/kvcache/lib/README.md)
* [Blob KV Client](src/client/blob_kv/README.md)
* [Chunk Engine](src/storage/chunk_engine/README.md)
* [WebUI](src/client/hf3fs-webui/README.md)
* [Trash CLI](src/client/trash_cli/README.md) and [hf3fs_cli Utilities](hf3fs_utils/README.md)
* [Data Placement](deploy/data_placement/README.md)
* [Running 3FS Containers](docker/README.md)

Additional component documentation can be found under `src/`.

## Performance

### 1. Cluster-scale bandwidth

The following figure shows the cluster-wide read and write bandwidth over one day on a 240-node production 3FS cluster while post-training and evaluation jobs run concurrently. Each storage node is equipped with a 96-core CPU, 12×96GB DDR5 6400 MHz RAM, 20×30.72TB PCIe 5.0×4 SSDs, and 2×400Gbps RDMA NICs. Aggregate read bandwidth averages 0.96 TiB/s and peaks at 4.67 TiB/s, while aggregate write bandwidth averages 0.25 TiB/s and peaks at 3.23 TiB/s; every 20 minutes, write bandwidth bursts to around 3 TiB/s for about 6 seconds during checkpoint writes.

<p align="center">
  <img src="docs/images/cluster_scale_bandwidth.png" alt="Cluster-scale read and write bandwidth over one day" width="600">
</p>

To benchmark a 3FS mount with fio, see the [USRBIO fio engine](benchmarks/fio_usrbio/README.md).

### 2. KVCache

KVCache is a technique used to optimize the LLM inference process. It avoids redundant computations by caching the key and value vectors of previous tokens in the decoder layers.

In our production LLM serving deployment, a dedicated 300-node 3FS instance stores ~100 PiB of KVCache. Over one day, it sustains an average aggregate read bandwidth of 6.3 TiB/s (peaking at 10.8 TiB/s) and an average write bandwidth of 530 GiB/s (peaking at 858 GiB/s) with a 14.7 ms median read latency per request. The large dedicated capacity maintains high KVCache hit rates (averaging ~95.0% for DeepSeek-V4-Flash and 97.6% for DeepSeek-V4-Pro) and day-level TTLs (at least 2.7 days for API and 7.7 days for chatbot) across a full week.

<p align="center">
  <img src="docs/images/kvcache_bw_latency.png" alt="KVCache aggregate read/write bandwidth and latency over one day" width="600">
</p>
<p align="center">
  <img src="docs/images/kvcache_hit_ttl_week.png" alt="KVCache hit rate and observed TTL lower bound over one week" width="600">
</p>

## Check out source code

After cloning the repository, check out the submodules:

```bash
git 
