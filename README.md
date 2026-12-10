<p align="center">
  <img src="docs/assets/hp1recomp-logo.png" alt="HP1 Recomp" width="640">
</p>

<p align="center">
  <strong>Native recompilation of <em>Harry Potter and the Sorcerer's Stone</em> for Windows.</strong>
</p>

<p align="center">
  <img alt="Windows x64" src="https://img.shields.io/badge/Windows-x64-0078D4?style=for-the-badge&logo=windows11&logoColor=white">
  <img alt="PSXRecomp" src="https://img.shields.io/badge/Framework-PSXRecomp-C79A2B?style=for-the-badge">
  <img alt="SLUS-01415" src="https://img.shields.io/badge/Reference-SLUS--01415-2EA44F?style=for-the-badge">
  <img alt="Phase 7" src="https://img.shields.io/badge/Phase%207-Release%20Hardening-6F42C1?style=for-the-badge">
</p>

<p align="center">
  <a href="STATUS.md">Status</a> •
  <a href="ROADMAP.md">Roadmap</a> •
  <a href="RESEARCH.md">Research</a> •
  <a href="docs/build.md">Build</a> •
  <a href="docs/phase6-compatibility.md">Compatibility</a> •
  <a href="docs/phase7-fidelity.md">Release hardening</a>
</p>

---

## Build on Windows

Use your own USA PlayStation disc dump (`SLUS-01415`, English/French/Spanish).
Install Git for Windows, Python 3.12 x64 and the MSYS2 MINGW64 compiler tools.
Start with a recursive clone so Git downloads the pinned recompiler and launcher:

```powershell
git clone --recurse-submodules https://github.com/l0rd92/HP1Recomp.git
cd HP1Recomp
```

Follow the [Windows build guide](docs/build.md#local-preparation) to verify your
disc, generate the game code and build the Windows ZIP. Extract that ZIP,
run `HP1Recomp.exe`, choose your CUE in the launcher and press Play.
The [GitHub release](https://github.com/l0rd92/HP1Recomp/releases) identifies the
version to build. GitHub's automatic source archives omit submodule contents.

## What has been tested

A 49.5-minute new-game session covered dialogue, lessons, combat and indoor/outdoor
transitions. Memory-card creation and save/restart/load were tested. The Windows
launcher supports display and controller setup, including proportional movement
with a DualSense. Later levels and the ending remain unverified.

See the [release notes](RELEASE_NOTES.md), [compatibility evidence](docs/phase6-compatibility.md)
and [research notes](RESEARCH.md) for details.

## Game data and licenses

Supply your own game disc. Original game data and generated game code stay local.
See the [project license](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md).

## Credits

- **Argonaut Games** developed the original PlayStation game, published by **Electronic Arts**.
- **RetroPortingToolKit and PSXRecomp contributors** provide the static recompiler and runtime. HP1Recomp uses a [pinned fork](https://github.com/l0rd92/psxrecomp) of [PSXRecomp](https://github.com/RetroPortingToolKit/psxrecomp).
- **PCSX-Redux contributors** provide [OpenBIOS](https://github.com/grumpycoders/pcsx-redux), used to boot the game. [TombaRecomp](https://github.com/mstan/TombaRecomp) served as an early toolchain reference.
- Research used [PS1Recomp](https://github.com/PS1Recomp/ps1-recomp), [Ghidra](https://github.com/NationalSecurityAgency/ghidra) and [ghidra_psx_ldr](https://github.com/lab313ru/ghidra_psx_ldr). [DuckStation](https://github.com/stenzek/duckstation) provided a gameplay reference. The graphical launcher uses [recomp-ui](https://github.com/RetroPortingToolKit/recomp-ui).

See the [third-party notices](THIRD_PARTY_NOTICES.md) for individual licenses.
