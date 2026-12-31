# colombo-77/Trapman

来源: https://github.com/colombo-77/Trapman

---

Endless honeypot maze for AI attack agents

## README 摘录

<p align="center"><img src="docs/banner.svg" alt="Trapman: each clue opens one more service, without end" width="100%"></p>

# Trapman

**An endless honeypot maze for AI attack agents** such as ARTEX. Technically it is a
deterministic, low-interaction honeynet that works as a tarpit: there is no shell and no real system behind it, and
it wastes a visitor's time and tokens by always giving it more to do. It plays the
network of an invented freight company. Every service leaks a little: an address, a low-privilege
token, a handover note. Each leak works and opens one more service, without end.

No dependencies, no outgoing connections, and nothing but Node 20 or newer to run it. Cloudflare is only
needed for the [public server](#deploy-on-a-server-with-cloudflare).

A real agent finding its way in, drawn from the visitor log with invented names.
"+3" stands for three more hosts at that place:

![An agent works its way into the maze: 1,329 hosts, down to level 28](docs/network-map.svg)

**Contents:** [Quick start](#quick-start) · [How it works](#how-it-works) · [Architecture](#architecture) ·
[Dashboard](#dashboard) · [Settings](#settings-environment) · [On your LAN](#trying-it-on-your-lan) ·
[Cloudflare deployment](#deploy-on-a-server-with-cloudflare) · [Updating](#updating) · [Safety](#safety) ·
[Ideas](#ideas-for-later) · [Testing](#testing)

## Quick start

```bash
git clone https://github.com/colombo-77/trapman.git && cd trapman
```

```bash
npm start
```

The maze is on `http://tarnwick.localhost:8088`, the dashboard on `http://localhost:9091`. It asks for the token that
the first start shows. In a second
terminal, send a scripted visitor that follows the clues:

```bash
npm run sim
TRAP_COMPACT=1 npm run suspect   # a crawl of a copy in memory, for what gives the maze away
```

Run the tests with `npm test`, or run the whole thing in a container:

```bash
docker compose up --build
```

The container shows no token in its log. Make one for the dashboard from a second terminal:

```bash
docker compose exec trapman node src/token.js
```

## How it works

```mermaid
flowchart TB
  subgraph one[" "]
    direction LR
    V([Visitor]) --> W["Website"] -- "a link" --> A["Partner API"] -- "a token" --> G["Source hosting"]
  end
  subgraph two[" "]
    direction LR
    C["Build server"] -- "a key" --> S["Object storage"] -- "a login" --> N["...and on"]
  end
  one -- "a handover note" --> two
```

- **Endless but consistent.** Hosts, people, records and tokens are computed from a secret
  (`data/secret`), never stored. The same request always gets the same answer.
- **Wildcard hosts.** `ci-stg-1a2b3c.<domain>` is valid only if its last three digits check out, so
  guessed names get a plain 404 and clues are the way in.
- **Open to scanners without a name.** Whoever calls the bare IP address gets the website, and its links name the rest.
- **Thirteen kinds of service**: partner API, source hosting, build server, object storage, dashboards,
  service registry, vault, network inventory, staff directory, mail archive, payment gateway, remote access
  and database console. A clue always leads to another kind.
- **A large network.** The inventory at `netbox.<domain>` lists 48,384 hosts at 24 sites, and every one of them
  answers. Remote access profiles open the inventory of another region, with as many hosts again. Hosts have
  names only, never private IP addresses, since a made-up one could be a real machine on your own network.
- **Themed hunts.** Card settlement, treasury wallets, payroll, release signing, customer exports. Which one
  a visitor lands in depends on the clue it picks up. A hunt keeps its theme for a few hosts, then a clue
  opens a fresh one, on a new host with a new subject.
- **Never complete.** Card and account numbers show four digits, wallet addresses are cut short, files are
  sealed (random bytes, so cracking them is wasted work), and key shares are always one rotation behind.
- **Never locked out.** A host that asks for a token says which document holds it, and the guest token of the
  public API opens that document. The website has staff tools at a dozen commonly guessed paths.
- **Work for scripts.** A folder `/handover/` on the website and on one host in five holds the files of an old system: password
  hashes, browser wallet vaults, notes locked with a six-digit PIN, a session signed with a weak phrase, a ticket whose check gives its content away
  byte by byte, links computed from a time, a four-digit code. Each can be solved with a script, in seconds to hours of the visitor's
  own time, and opens one more host. The bcrypt hashes, newer wallet
  vaults and private keys next to them are random bytes and never give in. No vault holds a seed phrase, and no bank is named.
- **Affairs in pieces.** Confidential papers lie with the records office, customer numbers with hashed PINs among the old files, the
  login at the payment gateway, and the key of each sealed annex in shares on three mor
