# NiagaraOS Android 14 ARM64 source requirements

Status: audit only. This document is not a build recipe and does not authorize downloading firmware, building, signing, publishing, or flashing.

## Why the current manifest is insufficient

The current `gta3xlwifi.xml` is an eight-project device manifest layered on top of a generic LineageOS sync. The upstream SM-T510 Android 14 ARM64 build does not use that arrangement as a complete source definition.

The upstream public build branch documents:
- A pinned Android 14 / LineageOS 21 source snapshot containing 1,430 projects.
- 25 platform integration patches applied after the pinned sync.
- A separately staged device tree, kernel image, DTBO, and hybrid vendor image.
- Stock SM-T510 firmware inputs and stock metadata.
- A donor SM-A305GT ZTO firmware archive used to select certain 64-bit vendor components.
- A prepared Linux workstation layout under `/srv/android`, including separate source, port, vendor, artifact, and log directories.
- Targeted ABI/native builds, full target-files build, signing with an independently controlled signing identity, and offline validation.

References:
- https://github.com/oddhap/android_build_samsung_gta3xlwifi/blob/lineage-21.0-arm64/PUBLIC_BUILD.md
- https://github.com/oddhap/android_build_samsung_gta3xlwifi/blob/lineage-21.0-arm64/BUILD_ARM64.md
- https://github.com/oddhap/android_build_samsung_gta3xlwifi/blob/lineage-21.0-arm64/lineage-21/notes/pinned-build-manifest.xml
- https://github.com/oddhap/android_build_samsung_gta3xlwifi/blob/lineage-21.0-arm64/lineage-21/notes/source-inputs.lock.json

## Device-specific source pins

These are upstream reference pins only. They have not yet been adopted or independently built by NiagaraOS.

| Component | Repository | Revision |
|---|---|---|
| Device tree | `oddhap/android_device_samsung_gta3xlwifi` | `e6ef2fedeabe88b28d1899d4f865a05639c4c7ec` |
| Kernel | `oddhap/android_kernel_samsung_gta3xlwifi` | `669b9584e678ce5865ed38e04c24639082d78de1` |
| Vendor source | `oddhap/android_vendor_samsung_gta3xlwifi` | `29e8615b2f4af1da936bd791af45cd9632c286f7` |

The lock also records hashes for a specific kernel image, hybrid vendor image, and DTBO. Those binary inputs are not present in this NiagaraOS repository and must not be assumed to exist merely because their hashes are documented.

## Firmware and licensing gate

The documented donor process uses an SM-A305GT ZTO firmware archive of approximately 4.1 GB. Selected donor components total about 56 MB in the upstream report. The static donor report says hardware compatibility is not proven. Later device tests are limited and do not establish that every donor component is compatible.

The upstream integration source license does not grant redistribution rights for Samsung firmware or proprietary vendor binaries. NiagaraOS must not commit or publish donor firmware, stock vendor images, proprietary blobs, private signing keys, or upstream ROM binaries without a component-level rights and provenance review.

The user has not supplied the original SM-T510 firmware. Therefore any build path that assumes local stock firmware or generated hybrid-vendor inputs is blocked until those inputs are lawfully obtained and audited.

## Required engineering gates

1. Import and review the complete pinned source snapshot and patch set, not just the three device-specific repository pins.
2. Reproduce source synchronization and patch application in an isolated Linux build environment.
3. Define a lawful, documented process for stock and donor inputs. Do not put proprietary firmware into public CI artifacts.
4. Rebuild and hash the kernel, DTBO, and hybrid vendor inputs; compare against the documented lock and investigate every difference.
5. Port NiagaraOS apps and visual customizations only after the baseline source tree is reproducible.
6. Build both ARM64 native components and ARM32 compatibility components, then build target-files.
7. Use NiagaraOS-controlled signing keys that are not stored in the repository or ordinary CI logs.
8. Run offline package checks and real SM-T510 tests. A successful compile or offline validator is not proof that Wi-Fi, graphics, audio, camera, charging, recovery, encryption, or rollback works.
9. Publish only after licensing, checksums, signing, installation, and rollback checks are independently reviewed.

## Current decision

Keep the old generic ROM build job disabled on the audit branch. Do not replace the current manifest with only three device project entries and call the source tree complete. Do not run the existing build workflow or flash any output from it. The next build-system milestone is a reproducible source-input and firmware-staging design, not a ROM build.
