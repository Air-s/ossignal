# pingdotgg/t3os

来源: https://github.com/pingdotgg/t3os

---

An OS for your agents. Pretty sloppy. Early alpha. Be careful.

## README 摘录

<img src="docs/header.svg" alt="t3os" width="100%">

> [!WARNING]
> This is an early alpha release. Use with caution. I'm sorry in advance for all the issues 🙃

## t3os is not for you.

It's not for me either. t3os was built for your agents.

If you only have one computer, you should not use t3os. If you plan to actually open and
look at the computer that you install this operating system on, you should not use t3os. If
you want something well maintained externally and reliable, you should not use t3os.

If you want an actual OS, t3os is not for you. It's literally just a bunch of hacks on top of
Ubuntu 26.04.

If you find yourself frustrated that your agents don't have what they need, that they waste
tokens calling syntaxes that your Mac doesn't support, that they hit permissions errors on
everything you want to do, that they're unable to take a screenshot to show you what work
they're doing, that multiple threads often step on each other and cause problems when you
work in parallel, that your resources aren't being utilized properly because of random
permission systems that are wasting half of your CPU, that you know your machine could do
more for your agents and it isn't. If any of that is true, you should give t3os a shot.

To put it simply, t3os is a headless operating system for you. Every image is created based
on your needs and expectations, and once flashed on a machine, that box is effectively now
subordinated into your fleet. If you have an old computer sitting around that could be
running agents, t3os is designed to be the best possible solution for those agents to run,
assuming you never plan on using the computer for other things.

I personally already run this operating system on half a dozen machines, and it has reduced
the machine-caused errors that my agents see in my day-to-day work by about 70% compared to
my Macs. Generally speaking, if the agent wants it, it's already there, and if it isn't, it
will be able to install it as it needs.

No more SSHing in just to type a sudo password. No more clicking 100 permission error flows
so that your agent can open a browser. It all kind of just works as long as your agent is
the one doing it.

\- [theo](https://x.com/theo)

# "The Slop Line"

Everything below this was written by my LLMs, not me.

## Start

**This erases the spare PC.** Open a coding agent on your own computer: T3 Code, Claude Code or
Codex. Paste this:

```text
Set up t3os for me. Run this command, then follow ~/t3os/setup/PLAYBOOK.md:
curl -fsSL -o ~/t3os.tar.gz https://github.com/pingdotgg/t3os/releases/latest/download/t3os.tar.gz && mkdir ~/t3os && tar xzf ~/t3os.tar.gz -C ~ && rm ~/t3os.tar.gz
If ~/t3os already exists, use that folder.
```

The agent looks at how your computer is set up and shows you one short plan. Say "go", and
it makes the stick, tells you what to press on the PC, and connects everything. Plan 30 to
60 minutes. Most of that is waiting.

The agent needs permission to run commands on your computer. The plan names
each drive that it erases, and has a table of what gets copied to the PC. You can read
[the playbook](setup/PLAYBOOK.md) first.

No agent? [Set it up by hand](docs/setup-by-hand.md).

After that, [daily use](docs/daily-use.md) says how to give it work, watch an agent, update
the PC and [remove t3os](docs/daily-use.md#remove-t3os). [Why agents need this](docs/why.md)
has the longer story.

## What it does to the PC

- **It erases the disk.** t3os cannot bring back your old system or files. Never use the
  USB stick to update. It erases the PC again.
- **It gives agents full control.** They can install programs and change every
  setting. `sudo` needs no password.
- **It stays awake,** and it restarts by itself after a crash.
- **It lets you in over SSH, with your key only.** A firewall refuses other new
  connections from the internet. Your own network can open what an agent starts. The
  disk is not encrypted. Read [Security](docs/security.md).
- **It counts itself once.** After the install, the PC sends us one anonymous "install
  completed" ping. [See all of it, or turn it off](docs/security.md#what-t3os-sends).

It installs normal Ubuntu 26.04 Server with Claude Code, Codex, [T3 Code](https://t3.codes)
and the settings that agents need. It is not a new Linux distribution.

## What you need

- A spare PC with a 64-bit Intel or AMD processor, 8 GB of RAM and 128 GB of disk.
  256 GB or more is better.
- A USB drive of 8 GB or more. It gets erased too.
- A Mac or Linux computer with about 10 GB free, to make the stick. Windows may work
  through WSL2, but nobody has tried it on a real PC.
- An Ethernet cable for the first start, if you can. Wi-Fi also works.
- A Claude or ChatGPT account, or an API key
- Optional: [Tailscale](https://tailscale.com), to reach the PC from anywhere

No spare PC yet? [Try it in a virtual machine](docs/setup-by-hand.md#try-it-in-a-virtual-machine).

## Status and limits

**This is Alpha Release 0.0.5.** It is early, and t
