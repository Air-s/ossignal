# khanhduytran0/3uFPSync

来源: https://github.com/khanhduytran0/3uFPSync

---

Standalone script to install 3uTools' FairPlay creds to device, allow permasigning of delisted apps

## README 摘录

# 3uFPSync

Goal: reuse 3uTools' own device-registration/AirFair sync service to allow
permasigning of delisted apps (for example, LocalDevVPN) by moving a
re-personalized IPA onto an iOS device, instead of reversing `afsync.rq`.

## Files

- `run.py` — runtime sync flow.
- `requirements.txt` — Python dependencies.
- `apps/LocalDevVPN_1.3.0.c1f2.ipa` — re-personalized test IPA (c1f2 credential,
  `Runner.app` selectors `e3cfae50`/`00000002`, `Anonymous`).
- Reverse-engineering extracts, ATC probes, and lldb helpers are kept outside
  this repository in sibling `../3uFairPlaySyncResearch/`.
- Local-only working data (`.venv/`, `artifacts/`) is gitignored and not
  included in the repository.

## Setup

Requires Python 3.10+ (tested with Python 3.13).

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Usage

Run with an optional device UDID; if omitted, the first USB-connected device is used (pass the UDID explicitly to target a network device):

```sh
python run.py [UDID]
```

The UDID may be dashed or 24-character hex; dashes are removed for the 3u cloud request.

## c1f2 credential and re-personalized IPA

The `c1f2` shorthand refers to the 16-byte (32-hex) FairPlay account credential:

```text
credential: c1f2fa8a9545286ebdc7dc59efc4ca3e
```

This is the credential used by 3uTools. `Runner.app`'s SINF decodes with it and
carries the matching device keybag selectors:

```text
user = e3cfae50
key  = 00000002
```

LocalDevVPN's original SINF used selectors `user=<redacted>`, `key=0000000a`
(the `bd9f` keybag entry). `apps/LocalDevVPN_1.3.0.c1f2.ipa` was produced by
re-personalizing the SIFNs: for the main `LocalDevVPN.app` and nested
`TunnelProv.appex` SIFNs, the `priv` record was unwrapped and re-wrapped under
`c1f2` while preserving the private work key, rights and encrypted pages; the
visible selectors were rewritten to `e3cfae50`/`00000002` and the buyer name set
to `Anonymous`. The credential alone is not enough: the visible selector pair
must match a device FairPlay keybag entry, otherwise installation fails with
"does not have a matching key in the FairPlay keybag". Re-personalization leaves
the outer SINF `sign` blob unchanged. Installation and launch still succeed on
the test device when the visible selector pair matches a device FairPlay keybag
entry, so the unchanged blob is not rejected on this path.

## libidm symbols

`/Applications/3uTools.app/Contents/Frameworks/libidm.1.0.0.dylib` (arm64,
unstripped C++):

```text
0x4c368  get_auth_server_data(const char*, PackType*, PackType**, vector<string>&)
0x4c81c  get_step_2_data(const char*, const char*, unsigned&, bin_t&, vector<string>&)
0x4c958  get_step_2_data_ex(const char*, unsigned&, bin_t&)
0x4ca68  send_step_3_data(const char*, int, int, unsigned, const char*, ...)
0x4cd2c  auth(void*, string&, string&, bool&, int)
0x4d1f4  sync_new(void*, sync_t_private*&, const char*, bool)
0x4d384  sync_send_requesting_sync(...)
```

## Call chain

From `CDeviceI4app::check_auth_state(bool,bool)` at
`0x1023fecc` in `/Applications/3uTools.app/Contents/MacOS/3uTools`:

```text
QStaticManager::getUrlAuth(int)
  -> https://a1-s.3u.com?pc_vs=9.01.010
     or https://a2-s.3u.com?pc_vs=9.01.010
auth(device, server, numbers, ok, 12)
  -> sync_new(..., "auth", true)
  -> sync_send_requesting_sync(..., server, ...)
       reads  /AirFair/sync/afsync.rq
       reads  /AirFair/sync/afsync.rq.sig
  -> send_step_3_data(server, ...)
       -> get_auth_server_data(server, ...)   // pack/CRC parser, not HTTP
       writes /AirFair/sync/afsync.rs
       writes /AirFair/sync/afsync.rs.sig
  -> send_FinishedSyncingMetadata()
-> CDeviceI4app::get_auth_file_flag(...)
     builds 3utools.acc with auth/serial/productiondate/region/modelnumber/udid
```

`get_auth_server_data` **is** the HTTP step: its call sites use
`curl_easy_init` (stub `0x82520`), `curl_easy_setopt` (`0x82538`), and
`curl_easy_perform` (`0x8252c`). It POSTs the binary `PackType` built by
`get_step_2_data` to the supplied server URL and parses the response. The
3uTools registration endpoint is therefore:

```text
https://a1-s.3u.com?pc_vs=9.01.010
https://a2-s.3u.com?pc_vs=9.01.010
```

The `a1`/`a2` choice comes from `QStaticManager::getUrlAuth(int)`. A GET to the
endpoint returns HTTP 200 with an empty body; an empty POST returns
`400 data err`, so the request body is the `PackType` pack, not a plain form.

`send_requesting_sync` builds the ATC `RequestingSync` plist; the exact
structure captured live via lldb is documented below (the fields live inside
`Params.HostInfo`, alongside `Params.Dataclasses` and `Params.DataclassAnchors`).

The actual sync service is **`com.apple.atc`**, not `com.apple.mobilesync`.
AFC is used for `/AirFair/sync/afsync.rq`, `afsync.rq.sig`, `afsync.rs`, and
`afsync.rs.sig`.

`QDialogFreeFish` is the separate 3uTools web-login/FreeFish flow:
`getAuthData()` reads `getI4WorkPath()/FreeFishAuth.json`, parses `authUrl`,
`userAuth`, 
