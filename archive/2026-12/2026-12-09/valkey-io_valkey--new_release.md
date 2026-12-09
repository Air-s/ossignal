# valkey-io/valkey 发布 9.2.2

来源: https://github.com/valkey-io/valkey/releases/tag/9.2.2

---

Valkey 9.2.2  -  Released Wed 09 December 2026
----------------------------------------------

Upgrade urgency SECURITY: This release includes security fixes we recommend you apply as soon as possible.

### Security Fixes
* CVE-2026-125939: Add a test for the script debugger use-after-free when the enabling client disconnects by @roshkhatri, @madolson (#5828)
* CVE-2026-125940: Fix a use-after-free when RESTORE loads a hash with a duplicate expired field by @roshkhatri, @madolson (#5822)
* CVE-2026-125941: Fix a heap buffer overflow in the argument splitter on arguments over 4 GiB, reachable through FUNCTION RESTORE by @roshkhatri, @madolson (#5823)
* CVE-2026-125943: Fix a heap buffer overflow in the script debugger's print command after a failed eval by @roshkhatri, @madolson (#5825)
* CVE-2026-125944: Fix Sentinel hello messages disclosing the primary's password and redirecting monitoring to an attacker address by @roshkhatri, @madolson (#5826)
* CVE-2026-125945: Fix Sentinel configuration injection through a newline in a hello hostname by @roshkhatri, @madolson (#5827)
* CVE-2026-125946: Fix an integer overflow in the HSETEX field count that leaks memory and corrupts the propagation vector by @roshkhatri, @madolson (#5821)
* CVE-2026-125947: Fix a use-after-free of the running Lua state when a function calls CLUSTER REPLICATE NO ONE by @roshkhatri, @madolson (#5824)

### Bug Fixes
* Fix replicas and the AOF diverging from the primary when `SET ... GET` uses an `IFEQ`/`IFNE` comparison value spelled `GET` by @madolson (#5090)
* Fix a replica crash with `repl-diskless-load swapdb` when it full syncs while its primary is importing a slot via `CLUSTER MIGRATESLOTS` by @madolson (#5143)
* Fix `ValkeyModule_GetClusterNodeInfo` failing the lookup or reading out of bounds when the node ID is not null terminated by @deepakrn (#2933)
* Fix a server crash when a module blocks a client on keys outside the command's slot in cluster mode; the call is now rejected with an error by @enjoy-binbin (#4541)
* Fix `HINCRBY` on hashes with expiring fields propagating rounded large integers on platforms with 53-bit `long double`, such as Apple ARM64 by @imasahiro (#5511)
* Fix a server crash during a forkless save when a command inside `EXEC` writes a key `EXEC` could not predict, such as after a `SWAPDB` by @madolson (#5113)
* Fix a replica keeping the old primary's dataset without resyncing when its primary changes while it loads a disk-based full sync by @madolson (#5144)
* Fix `EXEC` without conditions failing with `NOPERM` when the connection's pre-transaction database is not permitted by the user's ACL by @madolson (#4889)
* Fix an active defrag crash when a pending `SUBSCRIBE`/`UNSUBSCRIBE` reply references a pubsub channel, and restore defrag of channel names by @yechielmer2 (#4971)
* Fix `valkey-check-rdb` and server startup hanging forever on an RDB file truncated inside a module value by @Baraa-Hasheesh (#5476)
* Fix hot-key tracking not counting `DEL`/`
