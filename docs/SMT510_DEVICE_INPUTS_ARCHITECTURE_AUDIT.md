# SM-T510 device inputs and architecture compatibility audit

Date: 2026-12-26

## Exact device source pins

The upstream Android 14 integration's `lineage-21/notes/source-inputs.lock.json` identifies these device-specific repositories and commit pins. Each exact commit was queried through the GitHub commit API and returned the requested SHA.

| Component | Repository | Branch | Pinned commit | Reachability |
|---|---|---|---|---|
| Device tree | `oddhap/android_device_samsung_gta3xlwifi` | `lineage-21.0-arm64` | `e6ef2fedeabe88b28d1899d4f865a05639c4c7ec` | Found |
| Kernel | `oddhap/android_kernel_samsung_gta3xlwifi` | `lineage-21.0` | `669b9584e678ce5865ed38e04c24639082d78de1` | Found |
| Vendor source | `oddhap/android_vendor_samsung_gta3xlwifi` | `lineage-21.0` | `29e8615b2f4af1da936bd791af45cd9632c286f7` | Found |

This proves that the three Git commit objects are retrievable. It does not prove the full device build succeeds or that the resulting firmware is safe to install.

## Critical architecture mismatch

The upstream `lineage-21/notes/build-guide.md` explicitly describes its product as:

- Android 14
- ARM32 userspace
- Existing ARM64 Samsung kernel

That is **not** a full ARM64 Android userspace build. The user's selected NiagaraOS target is Android 14 with ARM64 userspace and ARM32 app compatibility. Therefore, this upstream port cannot be adopted unchanged as the requested architecture.

The distinction matters: an ARM64 kernel alone does not make Android's framework, native libraries and system services 64-bit. A separate ARM64 userspace integration and device validation would be required. The current audit has not established that such a complete SM-T510 implementation exists.

## Firmware and donor dependency

The upstream firmware lock identifies a donor firmware package for **SM-A305GT**, region ZTO, with an archive size of 4,113,037,684 bytes. The donor summary explicitly reports `hardware_compatibility_proven: false`.

The donor summary lists selected ARM64 graphics and Exynos7904-related components, but the presence of matching chipset labels or ELF architecture is not proof that the binaries are compatible with the SM-T510's kernel, firmware interfaces, memory layout or hardware configuration.

The upstream source-input lock also records that its hybrid vendor image differs from stock, that Android 14 full hardware validation is incomplete, and that the 2026-12-22 candidate was not physically tested on LineageOS 21. Those upstream artifacts and checksums are reference evidence only. They are not NiagaraOS build inputs.

**NiagaraOS will not copy or redistribute the donor firmware, proprietary binaries, stock vendor images, or prebuilt ROM artifacts as part of this audit.** Their licensing, provenance and device compatibility would need separate review. The user has also stated they do not have the original Samsung firmware stored locally.

## Build environment dependency

The upstream build guide expects an independent Ubuntu 22.04 checkout under `/srv/android`, pre-restored stock vendor and kernel inputs, staged device files, pinned platform patches, and a set of image/layout/package/VINTF/vendor-policy checks. This is not a self-contained GitHub Actions build recipe and cannot be treated as a drop-in replacement for NiagaraOS's current workflow.

## Decision

- Device tree, kernel and vendor source commit pins: reachable.
- Requested full ARM64 Android 14 userspace: **not provided by this upstream integration**.
- Donor firmware compatibility: explicitly unproven.
- NiagaraOS build readiness: **blocked**.
- ROM workflow: remains disabled.

Do not generate a flashable ZIP from these findings. The next engineering decision is to locate and audit a genuinely ARM64-userspace SM-T510 Android 14 baseline, or explicitly change the architecture target before any build pipeline is enabled.
