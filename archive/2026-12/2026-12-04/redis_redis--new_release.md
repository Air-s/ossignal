# redis/redis 发布 8.12.1

来源: https://github.com/redis/redis/releases/tag/8.12.1

---

Update urgency: `HIGH`: There are critical bugs that may affect a subset of users.

### Bug fixes

- #16307 With TLS enabled, clients could hang in the TLS handshake (and stay in `CLIENT LIST`) once the server had more than 1024 connections, due to an out-of-bounds read in the event loop
