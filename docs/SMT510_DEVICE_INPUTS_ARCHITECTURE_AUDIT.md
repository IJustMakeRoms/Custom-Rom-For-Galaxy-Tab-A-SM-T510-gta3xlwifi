# SM-T510 device inputs and architecture compatibility audit

Date: 2026-12-26

## Correction: a native ARM64 Android 14 build does exist

A follow-up check found the separate `INSTALL_ARM64.md` release guide on the same upstream branch. The earlier version of this report relied too heavily on the general `lineage-21/notes/build-guide.md`, which describes the ARM32-userspace port. That guide is not the architecture description for the separate ARM64 release.

The upstream release guide explicitly identifies the 2026-12-22 build as **Android 14, native ARM64 Android with ARM32 app support**, for SM-T510 / `gta3xlwifi` only. This matches the architecture selected for NiagaraOS. The previous conclusion that no such SM-T510 baseline had been established was incorrect and is superseded by this correction.

Evidence:
- Upstream ARM64 install guide: https://github.com/oddhap/android_build_samsung_gta3xlwifi/blob/lineage-21.0-arm64/INSTALL_ARM64.md
- Upstream release: https://github.com/oddhap/lineageos21_gta3xlwifi/releases/tag/lineage-21.0-arm64-20261222
- Upstream branch head checked: `9453cb5c8d7bc4962946f75ddfe52fc193da6bc1` (2026-12-23).

## Exact device source pins

The upstream Android 14 integration's `lineage-21/notes/source-inputs.lock.json` identifies these device-specific repositories and commit pins. Each exact commit was queried through the GitHub commit API and returned the requested SHA.

| Component | Repository | Branch | Pinned commit | Reachability |
|---|---|---|---|---|
| Device tree | `oddhap/android_device_samsung_gta3xlwifi` | `lineage-21.0-arm64` | `e6ef2fedeabe88b28d1899d4f865a05639c4c7ec` | Found |
| Kernel | `oddhap/android_kernel_samsung_gta3xlwifi` | `lineage-21.0` | `669b9584e678ce5865ed38e04c24639082d78de1` | Found |
| Vendor source | `oddhap/android_vendor_samsung_gta3xlwifi` | `lineage-21.0` | `29e8615b2f4af1da936bd791af45cd9632c286f7` | Found |

This proves that the three Git commit objects are retrievable. It does not prove the full device build succeeds or that the resulting firmware is safe to install.

## ARM64 release status and test limits

The 2026-12-22 release guide states that the ROM is signed, uses SELinux enforcing and file-based encryption, and supports ARM32 apps. Its validation report records a 917,221,455-byte ZIP and SHA-256:

`7ce8c4ac92abba2608eda477f8403eb291bcd398d6dd7536a7048e3479e74780`.

The report says 13 offline checks passed. It also explicitly says the 2026-12-22 build was **not physically tested on LineageOS 21**. Some hardware results cited in the install guide apply to earlier LineageOS 21 ARM64 builds, not necessarily this exact release. Bluetooth pairing/playback/reconnect and several updated components remain listed for physical confirmation.

This is a credible architecture-matched upstream baseline, not proof that NiagaraOS is built or tested. Its prebuilt ZIP must not be relabelled or redistributed as NiagaraOS.

## Firmware and donor dependency

The upstream firmware lock identifies a donor firmware package for **SM-A305GT**, region ZTO, with an archive size of 4,113,037,684 bytes. The donor summary explicitly reports `hardware_compatibility_proven: false`.

The donor summary lists selected ARM64 graphics and Exynos7904-related components, but the presence of matching chipset labels or ELF architecture is not proof that the binaries are compatible with the SM-T510's kernel, firmware interfaces, memory layout or hardware configuration.

The upstream source-input lock also records that its hybrid vendor image differs from stock and that full Android 14 hardware validation is incomplete. Those upstream artifacts and checksums are reference evidence only. They are not NiagaraOS build inputs.

**NiagaraOS will not copy or redistribute the donor firmware, proprietary binaries, stock vendor images, or prebuilt ROM artifacts as part of this audit.** Their licensing, provenance and device compatibility would need separate review. The user has also stated they do not have the original Samsung firmware stored locally.

## Build environment dependency

The upstream build guide expects an independent Ubuntu 22.04 checkout under `/srv/android`, pre-restored stock vendor and kernel inputs, staged device files, pinned platform patches, and image/layout/package/VINTF/vendor-policy checks. This is not a self-contained GitHub Actions build recipe and cannot be treated as a drop-in replacement for NiagaraOS's current workflow.

## Updated decision

- Device tree, kernel and vendor source commit pins: reachable.
- Native ARM64 Android 14 userspace with ARM32 app support: **confirmed in the upstream release documentation**.
- Exact 2026-12-22 upstream release: 13 offline checks reported passed; not physically tested on LineageOS 21 for that build.
- Donor firmware compatibility: explicitly unproven.
- NiagaraOS build readiness: **still blocked** until the upstream source pipeline, proprietary-input provenance, build reproducibility, NiagaraOS customisations and device validation are audited.
- NiagaraOS ROM workflow: remains disabled.

Do not generate or flash a NiagaraOS ZIP from these findings. The next engineering step is to audit the actual ARM64 release build scripts, pinned platform source, patch set, staging requirements and licensing boundaries, then design a reproducible NiagaraOS build from source without copying the upstream ROM artifact.
