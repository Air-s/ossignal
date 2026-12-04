# containerd/containerd 发布 v2.4.3

来源: https://github.com/containerd/containerd/releases/tag/v2.4.3

---

Welcome to the v2.4.3 release of containerd!

The third patch release for containerd 2.4 contains various fixes
and updates.

### Highlights

#### Container Runtime Interface (CRI)

* Fix image pulls being cancelled for no progress while layers are being unpacked ([#14618](https://github.com/containerd/containerd/pull/14618))

#### Image Distribution

* Fix image pulls attempting registry hosts configured without pull capability ([#14660](https://github.com/containerd/containerd/pull/14660))
* Fix image push hanging indefinitely when registry authorization fails ([#14448](https://github.com/containerd/containerd/pull/14448))

#### Image Storage

* Fix regression where content copy rejected "-1" as an unknown size ([#14435](https://github.com/containerd/containerd/pull/14435))

#### Runtime

* Apply hardening to deny AF_ALG and AF_VSOCK sockets in the default AppArmor profile ([#14679](https://github.com/containerd/containerd/pull/14679))
* Fix default AppArmor profile denying signals and ptrace between processes of the same container when profiles are stacked ([#14591](https://github.com/containerd/containerd/pull/14591))
* Fix task state queries timing out while a runc shim is deleting a process ([#14484](https://github.com/containerd/containerd/pull/14484))
* Fix tasks being omitted from task list and get when the shim State call times out ([#14489](https://github.com/containerd/containerd/pull/14489))

#### Snapshotters

* Fix overlay directory removal and rename failures in rootless mode with tmpfs root on Linux 6.6+ ([#14613](https://github.com/containerd/containerd/pull/14613))

Please try out the release binaries and report any issues at
https://github.com/containerd/containerd/issues.

### Contributors

* Maksym Pavlenko
* Sebastiaan van Stijn
* Samuel Karp
* Mike Brown
* Phil Estes
* Akihiro Suda
* Antonio Ojea
* Paweł Gronowski
* Sebastien Tardif
* Tariq Ibrahim
* Wei Fu
* Davanum Srinivas
* Derek McGowan
* Eric Curtin
* Ivan Hell
* Md Tahsin Rahman
* Michael Zappa
* Mykhaylo Sul
* Srinivas Chippagiri
* Tõnis Tiigi
* jony montana
* panadaWall
* psamuelvijay

### Changes
<details><summary>78 commits</summary>
<p>

* Prepare release notes for v2.4.3 ([#14648](https://github.com/containerd/containerd/pull/14648))
  * [`5f0ebb410`](https://github.com/containerd/containerd/commit/5f0ebb41091ea070e643607d4040e2df0901e90a) Prepare release notes for v2.4.3
* runtime/v2: re-resolve stale shim binary path on load ([#14683](https://github.com/containerd/containerd/pull/14683))
  * [`578e217e5`](https://github.com/containerd/containerd/commit/578e217e53ce7c11e945b4d1a14f4ec010f04f94) runtime/v2: re-resolve stale shim binary path on load
* docker: fetch only from hosts with pull capability (backport of f50f9… ([#14660](https://github.com/containerd/containerd/pull/14660))
  * [`4c853b58a`](https://github.com/containerd/containerd/commit/4c853b58ae180478af595483e28865a52c07086e) docker: fetch only from hosts with pull capability
* contrib/apparmor: d
