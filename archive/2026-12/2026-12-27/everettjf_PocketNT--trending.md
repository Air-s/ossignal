# everettjf/PocketNT

来源: https://github.com/everettjf/PocketNT

---

A user-mode NT kernel that runs Windows on ARM64 programs natively on Android: no VM, no translation, no JIT.

## README 摘录

<img src="site/static/icon.svg" width="96" height="96" alt="The PocketNT icon: the Android robot with a window in its body">

# PocketNT

**Run Windows programs on Android: ARM64 natively, x64 with Windows' own translator.**

PocketNT is a user-mode NT kernel. It loads unmodified Windows programs and Microsoft's own DLLs
into ordinary Android processes, where ARM64 code runs directly on the phone's CPU, and it answers the
system calls they make. There is no virtual machine. Programs for Intel and AMD (x64) run too: Windows 11 for Arm brings
a translator for them, Prism, and PocketNT runs it.

[![Watch the video on YouTube: PocketNT 0.2.0 runs x64 Windows programs on a Pixel 10 Pro](site/static/images/video-x64.jpg)](https://youtu.be/5ws9RY33JBY)

**New in 0.2.0: x64 programs** (1:40, above). The first video shows the way
[from the download of Windows to its desktop](https://youtu.be/SWrLO1bKi5s) (1:49):

[<img src="site/static/images/video.jpg" width="320" alt="Watch the first video on YouTube: PocketNT 0.1.0, from the download of Windows to its programs">](https://youtu.be/SWrLO1bKi5s)

![Explorer on a Pixel 10 Pro](site/static/images/explorer.jpg)

| Start | Window switcher |
| --- | --- |
| ![The Start menu](site/static/images/start.jpg) | ![The window switcher over Task Manager](site/static/images/switcher.jpg) |

| LibreOffice Calc, x64 | Audacity 4, x64 |
| --- | --- |
| ![LibreOffice Calc for x64 with a table and a chart](site/static/images/calc-x64.jpg) | ![Audacity 4 for x64 plays a track](site/static/images/audacity-x64.jpg) |

![PowerShell on the desktop](site/static/images/powershell.jpg)

[Website](https://pocketnt.com) · [Software that runs](https://pocketnt.com/software) · [Discord](https://discord.gg/GJquA7AbEs) · [Telegram](https://t.me/pocketnt) · [Report a problem](https://github.com/everettjf/PocketNT/issues)

These pictures are from the app on a Pixel 10 Pro, with an English Windows.

## Status

PocketNT is young: 0.1.0 was its first public version, and many programs will not start yet.

It has been tested on one device, a Pixel 10 Pro, with Windows 11 Pro 26H2 (build 26300.10251),
in English and in Simplified Chinese. We have no other phones to try it on, so this is where
[your report](https://github.com/everettjf/PocketNT/issues) helps most.

| Area | Works today |
| --- | --- |
| Phone | Setup on the phone alone, with the download of Windows; the app in English and Simplified Chinese, touch, programs as Android windows, the phone's files as a drive |
| Desktop | Icons, wallpaper, Recycle Bin, drag and drop, and a clipboard shared with Android |
| Shell | PocketNT's own Start menu with search, taskbar, window switcher, notification area and notifications |
| Folders | Explorer's windows: browse, copy, move, rename, delete, undo, properties, Control Panel |
| Programs | Microsoft Edge, Firefox, Visual Studio Code, LibreOffice, Paint.NET, VLC, 7-Zip, Notepad++, Git, Node.js, Python and [more](docs/programs.md); Windows' own Notepad, Registry Editor and Task Manager |
| x64 programs | Through Prism, with Direct3D 11 on the GPU and sound: LibreOffice, Audacity, Obsidian, qBittorrent, RetroArch, ScummVM, Chocolate Doom, MPC-HC, Notepad++, Node.js, Python and [more](docs/programs.md#for-x64) |
| Frameworks | .NET 10 and .NET Framework 4.8, with WinForms and WPF; PowerShell 5 and 7; Electron; management consoles such as Services and Event Viewer |
| Installers | Windows Installer packages (MSI), with their entries in Start and in the list of programs |
| Command line | `cmd.exe` and many of the System32 console tools, in a console window or over adb |
| System | A user account that logs on, services, `lsass`, local RPC and COM, the phone's time zone |
| Network | Sockets, DNS, HTTPS and `ping` |
| Graphics | Direct3D 11 on the phone's GPU through Vulkan; Direct2D, DirectWrite and DirectComposition; Direct3D 9 and 12 on the processor |
| Sound | Programs play and record through Android's audio |

PocketNT runs 64-bit programs: ARM64 ones, and since 0.2.0 also x64 ones, which is new and less tested. Where a program has an
ARM64 version, take that: it starts faster. 32-bit programs (x86) do not run, and that includes the installers of many 64-bit
programs. [Programs that work](docs/programs.md) says what to get instead.

Not supported yet: Store and other packaged apps (the Windows 11 Start menu, taskbar and Settings are
such apps), printing, AAC sound, and Windows' own firewall and task scheduler. The
[roadmap](docs/roadmap.md) says what comes next and lists the known limits.

**On security.** Programs run with the rights of the Android app that hosts them, and nothing more.
Inside, PocketNT does not enforce Windows' own boundaries: file permissions, restricted tokens and app
containers are kept but not checked. A browser's sandbox starts, but protects less than it does on
Windows. Do not use PocketNT to open what you do not trust.

## Install

You need an arm64 phone or tablet with Android 12
