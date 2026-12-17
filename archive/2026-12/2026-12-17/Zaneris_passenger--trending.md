# Zaneris/passenger

来源: https://github.com/Zaneris/passenger

---

An open-source IDE for C# and .NET, built with Avalonia, for Windows, macOS and Linux: a Roslyn-powered editor, its own debugger with Hot Reload, a CPU and memory profiler, XAML tooling for Avalonia and WPF, and an MCP server for coding agents.

## README 摘录

# Passenger

**Debugger, profiler and Hot Reload, built in.** The free IDE for C# and .NET: step back from any stop through what led
to it, read every line's values, change the code while it runs, see where the time and memory go, query and edit your
databases, watch your XAML take shape as you type, and debug every service of a compose file or an Aspire app. Your
coding agent can use all of it too. Built on .NET 11, it reads C# 15 and steps runtime async as written
([.NET 11](#net-11-and-c-15)). Free and open source under MIT, for Windows, macOS and Linux ([installing](#installing)),
in English and ten more languages ([your language](#in-your-language)).

<p align="center">
  <a href="https://passenger-ide.net">Website</a> •
  <a href="https://passenger-ide.net/#download">Download</a> •
  <a href="docs/release-notes/0.5.7.md">What's new in 0.5.7</a> •
  <a href="#what-it-does">What it does</a> •
  <a href="#installing">Installing</a> •
  <a href="#your-coding-agent-using-the-ide-as-you-do">Your coding agent</a> •
  <a href="#building">Building</a> •
  <a href="CONTRIBUTING.md">Contributing</a>
</p>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="site/images/step-back-light.webp">
  <img src="site/images/step-back-dark.webp" alt="Passenger stopped on an unhandled exception in a C# method: the exception's card under the line that threw it, with its message, Step Back to the Call That Threw and its stack trace, and below it the Debug window's Timeline listing the method's three recorded calls with their arguments and results, beside the frames and the values">
</picture>

Tools like these are usually found in paid IDEs or add-ons. In Passenger they are part of the IDE, free and open source
under MIT, for work and personal projects alike, with no account, no license key and no telemetry:

- **Step back debugging, on from the first session:** every program you debug records as it runs, so from any stop, an
  unhandled exception's included, you step back through the calls that led there with their values, and see which code
  ahead won't run.
- **A debugger with Hot Reload:** your edits put in the running program, the values methods returned, Smart Step Into,
  snapshot points that don't stop the program, decompiled libraries, and several programs debugged at once.
- **CPU and memory profiling:** call trees, flame graphs, and heap snapshots compared.
- **DB Deck, for your databases:** SQLite, PostgreSQL, SQL Server, MySQL, MongoDB, Redis, DynamoDB, Azure's and AWS's
  and more, browsed, queried with completion from the live schema, and edited in one transaction.
- **Designers and live trees:** a Windows Forms designer on Windows, drawn by Windows Forms itself, XAML previews for
  Avalonia, WPF and .NET MAUI as you type, the running app's Live Visual Tree, WinUI's too, and XAML Hot Reload.
- **Coverage and continuous testing:** the lines and branches a test run reached, marked in the gutter, and the tests
  your edit reaches rerun as you save.
- **An IDE your AI agent can drive:** Claude Code, Codex, GitHub Copilot, Antigravity or any MCP agent builds, tests,
  debugs and profiles through Passenger, and tries the app or game it builds.
- **Live requests with their SQL,** N+1s marked, and **EF Core migrations** with what would stop `dotnet ef` fixed
  first.
- **Debugging in containers and under Aspire:** every .NET service of a compose file, a Dockerfile or an AppHost
  debugged, reloaded and profiled where it runs, Aspire's metrics charted.
- **Blazor WebAssembly, debugged in the browser,** beside the server's code, Hot Reload keeping the page up.
- **Failed tests, pictured:** a failed Avalonia headless test (xUnit v3) carries a picture of each window as it was, in
  a Unit Tests window that runs xUnit, NUnit, MSTest and TUnit, and Godot's GdUnit4, GUT and GoDotTest.
- **Local History and a three-way merge:** every version of your files Passenger has seen, and Git's conflicts merged.
- **Godot 4 games, in C# and GDScript:** the game run, debugged, profiled and Hot Reloaded, its C# checked against its
  scenes, its GDScript and shaders read as Godot reads them, and the running game's tree and values beside the code.

Coming from Visual Studio? Its keys are the default, and VS Code's and IntelliJ IDEA's are a setting away, each as
Rider's keymaps have it. On a Mac, where Visual Studio for Mac was retired in August 2024, Passenger is a full .NET IDE
that runs natively on Apple Silicon and Intel Macs.

What comes next is in the [milestones](https://github.com/Zaneris/passenger/milestones), the release in progress among
them. The pictures here are of sample projects committed to this repository, in your system's light or dark.

## What it does

### .NET 11 and C# 15

Passenger is built on .NET 11 and runs on its own copy of it, carried inside it; your projects can target .NET 8 or
later. C# 15 reads as C# 15: a union is colored where you declare it and shows in the debugger as the value it holds,
a
