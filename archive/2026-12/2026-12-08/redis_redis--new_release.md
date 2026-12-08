# redis/redis 发布 8.12.2

来源: https://github.com/redis/redis/releases/tag/8.12.2

---

Update urgency: `SECURITY`: There are security fixes in the release.

### Security fixes

- Lua debugger (`SCRIPT DEBUG`) I/O was bound to a global connection rather than the client running the script, which could allow access across ACL users and lead to a use-after-free
- Sentinel: a run ID or address received in a hello message was written to `sentinel.conf` unquoted, so a crafted value could inject lines into the config file, which may lead to Remote Code Execution
- ACL: after a client's user was deleted or its authentication was revoked, commands it still ran (queued in `MULTI`/`EXEC`, or a blocked command woken before the client was freed) ran as the `default` user
- Vector Sets: Deeply nested JSON used in Vector Set queries could cause the server to crash
