# NiagaraOS ARM64 baseline audit

Status: research checkpoint only. This branch does not contain a flashable ROM or a validated build workflow.

## Target

- Samsung Galaxy Tab A 10.1 (2019) Wi-Fi
- Model: SM-T510
- Device codename: gta3xlwifi
- SoC: Exynos 7904
- Target userspace: ARM64 with ARM32 application compatibility
- Base: Android 14 / LineageOS 21

## Candidate upstream baseline

The upstream project publishes an SM-T510 ARM64 LineageOS 21 release:

- Release: https://github.com/oddhap/android_build_samsung_gta3xlwifi/releases/tag/lineage-21.0-arm64-20261015
- ROM asset: lineage-21.0-20261015-UNOFFICIAL-gta3xlwifi-arm64.zip
- Published asset size: 904,523,305 bytes
- Published SHA-256: f4505aef35f10de09c629dfb6cdfffd219e5a01bf7b67c5b5bf7a6a0ad093781
- Release notes describe physical installation and testing on the SM-T510, including basic hardware, graphics, GApps and recovery checks.

This is a candidate reference baseline for source and compatibility investigation. It is not a NiagaraOS build, and its binary contents must not be redistributed or modified without checking the upstream licence and every included component's redistribution terms.

## Newer candidate is not an automatic replacement

The upstream 22 December 2026 candidate reports passing offline package checks, but its validation record explicitly says the complete build was not physically tested on LineageOS 21. Do not treat it as a proven device-tested upgrade.

## Important dependency warning

The upstream ARM64 process uses selected 64-bit components from an SM-A305GT donor firmware. Its donor summary explicitly says hardware compatibility is not proven. Do not blindly reuse donor blobs or firmware images. Require component-level provenance, licensing review, ABI/dependency checks and device testing.

## Existing NiagaraOS pipeline: blocked

The current `.github/workflows/build-rom.yml` is not compatible with the upstream ARM64 build process. It uses a generic LineageOS `repo init` + `repo sync` flow and a local manifest whose device/vendor project references are invalid or unavailable on the declared branches. The upstream ARM64 build instead relies on a pinned source snapshot, patches, staging inputs and specialized validation scripts.

Other workflow risks that must be resolved before any build is enabled:

- Confirm the exact device tree, kernel, vendor and proprietary input provenance.
- Replace the invalid local manifest with a source definition matching the selected upstream baseline.
- Audit every download and pin immutable versions and SHA-256 digests.
- Verify the launcher and all APK imports are compatible and legally redistributable.
- Do not grant privileged permissions or all-files access automatically. Apps must request user-controlled special access through Android Settings.
- Compile and test NiagaraSettings and the charging UI before including them in a release.
- Build, sign, inspect and validate the final target-files/OTA package before publishing it.

## Current decision

- Do not run the existing NiagaraOS workflow.
- Do not flash any ZIP produced by the existing workflow.
- Use the October 15 upstream release as a reference for the next source audit, not as a NiagaraOS release.
- Keep all NiagaraOS feature work separate from device-specific kernel, vendor, partition and firmware changes until the base build is understood.

## Next engineering tasks

1. Audit the upstream release's source manifest, patch set, input locks, build scripts and redistribution licences.
2. Identify which inputs can be fetched reproducibly by GitHub Actions and which require user-supplied or otherwise restricted firmware.
3. Create a preflight-only workflow that validates inputs and checksums without flashing or publishing.
4. Port NiagaraOS customizations only after the baseline build pipeline is reproducible.
5. Require real SM-T510 device validation before calling any NiagaraOS image stable.


## Follow-up source and licensing audit (26 December 2026)

### Corrected baseline assessment

The October 15 release is not the newest useful reference. The upstream build repository's current status record documents a later 28 November 2026 build, `gta3xlwifi.arm64.20261128.104453`, with SHA-256:

`a1c9fcfc4a834fd81f7967bd651fa9f606a1d50c0213db98864b9cd0c804ad2c`

Its validation report records 13 offline checks passing and a limited physical test of a clean install with MindTheGapps plus an unclean reboot/e2fsck regression check. It does **not** claim full hardware validation; the report marks TWRP physical testing false and OTA/addon.d tests false. Therefore:
- October 15 remains the strongest documented broad hardware-smoke-tested release in the published validation record.
- November 28 is a newer source/build reference with a limited additional physical regression test.
- December 22 is newer still, but its validation record says it has not been physically tested on LineageOS 21.
- None of these is a NiagaraOS image.

References:
- https://github.com/oddhap/android_build_samsung_gta3xlwifi/blob/lineage-21.0-arm64/BUILD_STATUS.md
- https://github.com/oddhap/android_build_samsung_gta3xlwifi/blob/lineage-21.0-arm64/reports/release-20261128-2/validation-summary.json
- https://github.com/oddhap/android_build_samsung_gta3xlwifi/blob/lineage-21.0-arm64/lineage-21/notes/source-inputs.lock.json

### Pinned source inputs found

The upstream lock file pins:
- Device tree: `oddhap/android_device_samsung_gta3xlwifi`, branch `lineage-21.0-arm64`, commit `e6ef2fedeabe88b28d1899d4f865a05639c4c7ec`.
- Kernel: `oddhap/android_kernel_samsung_gta3xlwifi`, branch `lineage-21.0`, commit `669b9584e678ce5865ed38e04c24639082d78de1`.
- Vendor source: `oddhap/android_vendor_samsung_gta3xlwifi`, branch `lineage-21.0`, commit `29e8615b2f4af1da936bd791af45cd9632c286f7`.
- Kernel image SHA-256: `c7b4a44fcb4f31ea53d86fe000270d6a20d0f9d3e5a84ae9249c9d0acba19aca`.
- Hybrid vendor image SHA-256: `80aaf6c792e6ab97132f05301db3882316325f54a7776fff4d7178c647f63282`.
- DTBO SHA-256: `b9041c37713a745290d9a0203423436b6caa7a1307ced79b6963b4f1f0271c4b`.

These are upstream reference pins, not yet adopted or verified in NiagaraOS. The upstream public build recipe also expects a 1,430-project pinned Android source manifest, 25 platform patches, a separately built DT2W kernel, original SM-T510 stock vendor inputs, and a donor SM-A305GT firmware archive. It assumes a prepared Linux build workstation with staged paths under `/srv/android`; it is not a simple GitHub Actions recipe.

### Firmware and redistribution boundary

The upstream integration repository has an Apache-2.0 license for its own covered source, but that license does not grant rights to redistribute Samsung firmware or proprietary vendor binaries. The device vendor repository explicitly describes its contents as proprietary Samsung/vendor files. The ARM64 donor report records 55,978,904 bytes of selected SM-A305GT files and explicitly says hardware compatibility is not proven in the static donor summary. The later release reports additional runtime checks, but those do not turn the donor firmware into freely redistributable material.

Do not copy donor firmware, stock vendor images, proprietary blobs, private signing keys, or upstream ROM binaries into NiagaraOS releases. A source build must obtain permitted inputs through a documented, lawful process and preserve each component's notices and terms.

References:
- https://github.com/oddhap/android_build_samsung_gta3xlwifi/blob/lineage-21.0-arm64/PUBLIC_BUILD.md
- https://github.com/oddhap/android_build_samsung_gta3xlwifi/blob/lineage-21.0-arm64/DONOR_REPORT.md
- https://github.com/oddhap/android_build_samsung_gta3xlwifi/blob/lineage-21.0-arm64/LICENSE
- https://github.com/oddhap/android_vendor_samsung_gta3xlwifi/blob/lineage-21.0/README.md

### NiagaraOS workflow blockers confirmed

The current NiagaraOS workflow is a generic LineageOS sync/build, while the upstream ARM64 source process is a staged and pinned integration. It requires local stock/donor inputs and generated artifacts that are not present in the NiagaraOS repository. Its current manifest is also not the upstream pinned source manifest.

Additional problems in the current workflow:
- It downloads some APKs from moving `latest` URLs without pinning version and digest.
- It uses an unverified GApps manifest/recipe that does not match the upstream documented ARM64 GApps integration.
- It grants ZArchiver all-files access using a boot-time app-op command. NiagaraOS must not silently grant this special access; the app should request it through Android's user-facing Settings flow.
- It removes stock app directories and injects privileged APKs without a reproducible source/license/SHA-256 lock.
- It assumes target-files paths and signing inputs without validating the exact upstream build layout.
- It does not stage or validate the required kernel, DTBO, hybrid vendor, stock metadata, or donor dependencies.

### Decision after this audit

Do not rebase the NiagaraOS branch directly onto a binary ROM ZIP. Do not transplant the upstream build scripts wholesale into GitHub Actions. The next safe engineering change is a preflight-only check that reports missing/invalid source pins and forbidden automatic permission grants. Only after that passes should a separate, reviewed source-build workflow be designed. The preflight must never flash a device, publish a ROM, download proprietary firmware, or handle signing secrets.
