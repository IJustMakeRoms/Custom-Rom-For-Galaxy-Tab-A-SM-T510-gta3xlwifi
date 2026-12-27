# SM-T510 Android 14 ARM64 Patch and Device-Tree Audit

Date: 2026-12-26

## Scope

Read-only audit of the upstream Android 14 / LineageOS 21 ARM64 integration for Samsung SM-T510 (gta3xlwifi), using the upstream build repository at commit `9453cb5c8d7bc4962946f75ddfe52fc193da6bc1` and the device tree pinned at `e6ef2fedeabe88b28d1899d4f865a05639c4c7ec`.

This report does not import upstream binaries, proprietary files, patches, or signing material into NiagaraOS.

## Findings

### 1. Platform patch set is a required build input

Upstream `lineage-21/notes/source-lock.json` contains 25 patch records. The records pin:
- Target source project path.
- Exact source revision.
- Patch filename.
- Patch SHA-256.
- Any new files introduced by the patch.

The corresponding `lineage-21/tools/apply-pinned-patches.py` verifies each patch checksum and each target repository HEAD, then checks forward/reverse applicability before applying patches. A check-only mode is available.

Consequences:
- The platform patches are not optional cosmetic changes.
- NiagaraOS cannot safely substitute a plain LineageOS 21 checkout and expect the SM-T510 ARM64 integration to build.
- A future integration must reproduce the source-lock checks and patch-application checks, and must audit patch contents/licensing before importing them.
- The lock includes platform changes in frameworks/base, frameworks/av, frameworks/native, system/core, system/netd, system/bpf, Connectivity, DnsResolver, Settings, Telephony, and other packages.

### 2. Device tree explicitly targets mixed ARM64/ARM32

The pinned `BoardConfig.mk` sets:
- `TARGET_ARCH := arm64`
- `TARGET_2ND_ARCH := arm`
- Primary ABI `arm64-v8a`
- Secondary ABIs `armeabi-v7a, armeabi`
- Exynos 7904 / universal7904 target identifiers.
- Physical, non-dynamic partition sizes.
- A prebuilt kernel path, prebuilt DTBO path, and prebuilt vendor image path.

The product makefile inherits `core_64_bit.mk` and sets the product name to `lineage_gta3xlwifi`, model SM-T510. This confirms the selected Android 14 native ARM64 userspace with ARM32 application compatibility is represented directly in the upstream device configuration.

### 3. The device tree is not self-contained

The board configuration expects these staged inputs:
- `device/samsung/gta3xlwifi/prebuilt/Image`
- `device/samsung/gta3xlwifi/prebuilt/dtbo.img`
- `device/samsung/gta3xlwifi/prebuilt/vendor.img`

The product/device files also depend on supporting configuration, overlays, init scripts, VINTF metadata, recovery files, and a release-tools extension. The build pipeline must prove the provenance, compatibility, and hashes of each staged image before use.

### 4. Proprietary vendor input remains a major blocker

The upstream firmware lock identifies a Samsung SM-A305GT donor firmware archive of 4,113,037,684 bytes. The donor summary explicitly records `hardware_compatibility_proven: false`.

The donor summary describes selected 64-bit graphics and related components, but the report does not establish that the donor firmware is legally redistributable or that every selected binary is compatible with the SM-T510. NiagaraOS must not copy donor firmware, stock vendor images, or proprietary blobs into its public repository or release without clear licensing and provenance.

The user previously said they do not have original Samsung firmware stored locally. This remains an unresolved input issue for reproducing the upstream vendor-staging pipeline.

### 5. Bluetooth implementation is present, but runtime validation is incomplete

The device tree contains a Bluetooth audio provider implementation and product properties enabling classic A2DP/AVRCP profiles while disabling unsupported profiles. This is evidence of an implementation path, not proof that Bluetooth audio works on the user's tablet.

The upstream Android 14 release notes state that Bluetooth pairing, playback, and reconnect still require physical confirmation on the Android 14 build. NiagaraOS must not claim Bluetooth audio is working until it is tested on the target device.

### 6. OTA/recovery integration is device-specific

The device tree's `releasetools.py` contains:
- Android 14 boot-header checks.
- Recovery encryption-header synchronization.
- A vendor-unmounted pre-write guard.
- Explicit vendor block-image OTA handling.

This code is tightly coupled to the target boot image, TWRP behavior, vendor image hash, and physical partition layout. It must not be copied into NiagaraOS without a separate review and test plan.

## NiagaraOS impact

The existing NiagaraOS audit branch should continue to treat upstream Android 14 ARM64 as a reference baseline, not as a ready-made NiagaraOS source tree or distributable ROM.

Before enabling a NiagaraOS build:
1. Resolve the complete source-sync and 25-patch integration with immutable revisions and reproducible checks.
2. Establish lawful, user-supplied or otherwise properly licensed provenance for required stock/vendor inputs.
3. Reconcile the exact upstream device tree, kernel, DTBO, vendor and partition assumptions with NiagaraOS.
4. Integrate NiagaraOS branding, settings, boot animation, and app choices as source changes, not by rebranding an upstream binary.
5. Add automated build/package validation and verify signing inputs.
6. Perform physical installation and hardware testing on an SM-T510, including Bluetooth audio if included in the release feature claims.

## Status

- Upstream Android 14 ARM64 architecture: confirmed in device configuration.
- Platform patch set: identified as 25 pinned records with a dedicated verifier.
- Device-tree staged-image dependencies: identified.
- Proprietary vendor provenance and compatibility: unresolved.
- NiagaraOS build: not run.
- NiagaraOS flashable ZIP: not produced.
- Physical hardware validation: not performed for NiagaraOS.

The NiagaraOS build workflow must remain disabled until the blockers above are resolved.
