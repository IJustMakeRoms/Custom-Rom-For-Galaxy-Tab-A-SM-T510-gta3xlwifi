# Upstream Android 14 ARM64 pipeline dependency audit

Date: 2026-12-26
Upstream repository: `oddhap/android_build_samsung_gta3xlwifi`
Audited branch head: `9453cb5c8d7bc4962946f75ddfe52fc193da6bc1`

## Scope

This report reviews the separate ARM64 pipeline scripts, not the general ARM32 `build-guide.md`. It does not copy scripts, binaries, keys, vendor images or ROM packages into NiagaraOS.

## Pipeline shape

The upstream flow is a staged local build, not a simple GitHub Actions Android build:

1. `sync-arm64.sh` initializes a standalone manifest from `lineage-21/notes/pinned-build-manifest.xml`, uses an existing local source checkout as a reference, syncs pinned platform projects and applies pinned patches.
2. `stage-arm64-device.py` modifies the device tree for mixed ARM64/ARM32 userspace, adds the 64-bit product base, stages a checked kernel image and DTBO, and stages a hybrid vendor image with a provenance report.
3. `build-arm64.sh` requires a source-sync completion marker and vendor-image report, takes a build lock, requires at least 50 GiB free, uses a dedicated output directory and invokes the Android build system.
4. `build-arm64-candidate.sh` performs targeted native builds and verifier steps before target-files and OTA tools.
5. Release configuration adapts signing and OTA handling. The signer refuses to generate keys and requires persistent signing material to already exist.

The scripts assume a prepared Ubuntu build host with fixed `/srv/android` directory structure. They are not directly runnable in this repository's current GitHub Actions workflow.

## Required inputs and blockers for NiagaraOS

| Input / dependency | Evidence in upstream scripts | NiagaraOS status |
|---|---|---|
| Pinned full Android platform source | Standalone pinned manifest, sync marker, patch lock/checks | Reference manifest exists in audit branch; full source not synced or built by NiagaraOS |
| Device tree | Staged and rewritten for ARM64 + ARM32 compatibility | Pinned source reachable; not integrated into NiagaraOS build |
| Kernel Image and DTBO | Exact SHA-256 checks before staging | Reference hashes known; actual verified local inputs are not staged |
| Stock SM-T510 vendor image / CWA1 files | Vendor hybrid builder reads `/srv/android/vendor-stock/images/vendor.img` and compares against stock contents | User previously stated no original Samsung firmware is stored locally |
| Donor SM-A305GT firmware | Hybrid builder copies selected proprietary donor files and verifies metadata/checksums | Compatibility explicitly marked unproven; not suitable for blind reuse or redistribution |
| Root access on build host | Hybrid vendor builder requires effective UID 0 to preserve ownership and SELinux xattrs | Not available in the current GitHub-only workflow |
| Persistent signing keys | Signer requires existing private key, certificate and public key files; it refuses to create them | NiagaraOS signing material has not been established |
| Large local build host | Fixed paths, source checkout, ccache, lock files and at least 50 GiB free | Not provisioned by this repository |
| Release validation | Image/layout/package/VINTF/vendor-policy/signature and hardware checks | NiagaraOS has no build artifacts or validation results |

## Important implementation details

- The device staging script explicitly sets `TARGET_ARCH := arm64`, `TARGET_2ND_ARCH := arm`, and inherits `core_64_bit.mk`. This is the concrete mixed-ABI configuration that supports native ARM64 Android and ARM32 apps.
- The hybrid vendor builder starts from the stock T510 vendor image and adds selected A305GT donor files. It checks that only a small explicit set of stock files changes, preserves ownership/modes/SELinux labels, checks filesystem space and runs `e2fsck`.
- The hybrid vendor image is not equivalent to a generic stock vendor image. The upstream OTA hooks explicitly add vendor partition handling and refuse installation if recovery cannot verify that vendor is unmounted.
- The release configuration modifies signing and OTA scripts while preserving existing release keys. Those operations are security-sensitive and cannot be replaced with newly generated or guessed keys.
- The scripts contain local absolute paths and assumptions about private artifacts. A successful source sync alone would not satisfy these prerequisites.

## Safety and reproducibility decision

Do not import the upstream scripts wholesale or copy its proprietary assets into NiagaraOS. First establish a legally sourced stock firmware input, review donor licensing and hardware compatibility, obtain a reproducible source build environment, and independently validate the device-specific image/OTA logic. Signing keys must remain private and must never be committed to GitHub.

The upstream ARM64 pipeline is now a useful architecture-matched technical reference. It is **not** yet a drop-in NiagaraOS build system. NiagaraOS build and release workflows remain disabled.
