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
