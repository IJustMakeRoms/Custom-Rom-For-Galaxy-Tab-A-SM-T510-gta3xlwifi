# Android 14 ARM64 upstream integration audit

Date: 2026-12-26

Target: Samsung Galaxy Tab A 10.1 (2019) Wi-Fi, SM-T510 / gta3xlwifi.

## Scope and conclusion

The existing NiagaraOS `gta3xlwifi.xml` is not a usable Android 14 source manifest. It contains device/vendor repository references that are unavailable and assumes a common `lineage-21.0` revision where the required source layout is not established.

The verified upstream ARM64 integration is not a small collection of device repositories. Its public build instructions require a pinned LineageOS 21 / Android 14 platform snapshot containing 1,430 projects, 25 platform patches, separately pinned device/kernel/vendor sources, and staged stock/donor firmware-derived inputs. Therefore, do not replace the current manifest with only the three device repositories and call it build-ready.

## Verified device source pins

From upstream `lineage-21/notes/source-inputs.lock.json`:

| Component | Repository | Branch | Commit |
|---|---|---|---|
| Device tree | `oddhap/android_device_samsung_gta3xlwifi` | `lineage-21.0-arm64` | `e6ef2fedeabe88b28d1899d4f865a05639c4c7ec` |
| Kernel | `oddhap/android_kernel_samsung_gta3xlwifi` | `lineage-21.0` | `669b9584e678ce5865ed38e04c24639082d78de1` |
| Vendor source | `oddhap/android_vendor_samsung_gta3xlwifi` | `lineage-21.0` | `29e8615b2f4af1da936bd791af45cd9632c286f7` |

These are upstream reference pins only. NiagaraOS has not yet adopted or independently verified them.

## Platform source and patch requirements

The upstream public build guide identifies:

- A pinned Android 14 / LineageOS 21 platform manifest with 1,430 projects.
- 25 platform patches, checked against pinned source revisions and patch SHA-256 values before application.
- A separate source sync process using the pinned manifest.
- A dedicated staging process for the device tree, kernel, DTBO, vendor image, stock metadata and other inputs.
- A complete Linux build workstation with the upstream directory layout and Android build dependencies.

The source manifest and patch set must be audited as a unit. A generic GitHub Actions checkout/sync job is not a substitute for the upstream staging and verification pipeline.

## Firmware and licensing blockers

The upstream ARM64 instructions require stock T510XXU5CWA1 / T510OXM5CVG2 vendor inputs and donor SM-A305GT ZTO firmware inputs. The donor lock describes a 4,113,037,684-byte archive. The upstream donor report explicitly says hardware compatibility is not proven.

The donor-derived selection includes graphics and Exynos7904 vendor components. Do not copy donor firmware, stock vendor images, proprietary blobs, private signing keys, or upstream ROM binaries into NiagaraOS without component-level compatibility, provenance and redistribution review.

The user has not supplied the original Samsung firmware. NiagaraOS therefore does not currently have the required locally staged stock/donor inputs.

## Safety and release gates

- Keep the NiagaraOS ROM build workflow disabled until a complete, reproducible source and input pipeline exists.
- Do not publish a flashable ZIP until build, signing, offline validation and device-specific physical testing are complete.
- Do not claim full hardware validation based on offline checks or limited smoke tests.
- Do not assume an upstream release is safe to flash as a NiagaraOS build.
- Preserve the user's ability to recover the tablet; vendor-image changes require a separately reviewed rollback plan.

## Current NiagaraOS status

This audit documents upstream requirements; it does not import upstream binaries or make the existing NiagaraOS source manifest buildable. The current source manifest remains blocked, and no NiagaraOS ROM ZIP has been built or validated.
