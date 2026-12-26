# Pinned source reachability spot-check

Date: 2026-12-26

## Scope

This is a limited live reachability check against GitHub's commit API for six representative GitHub projects from `manifests/upstream-lineage-21-pinned.xml`. Each API response returned the exact pinned commit SHA.

| Project path | Repository | Pinned commit | Result |
|---|---|---|---|
| `build/make` | `LineageOS/android_build` | `bc95152efc6a43f3b103b1848c946e9bf8d4e493` | Found |
| `build/soong` | `LineageOS/android_build_soong` | `7e2be266cfde19c5e0cbc8e4ed016d5572abd4fb` | Found |
| `frameworks/base` | `LineageOS/android_frameworks_base` | `d4d76baa424bd1c634ac6f3a537d4b1c0b03ae15` | Found |
| `hardware/samsung/nfc` | `LineageOS/android_hardware_samsung_nfc` | `51321dd6bc591f9195fa17e00131a16c444fbdf8` | Found |
| `packages/apps/Settings` | `LineageOS/android_packages_apps_Settings` | `7a93aff93ec521f9e30c82232e6245248476124e` | Found |
| `packages/apps/SettingsIntelligence` | `LineageOS/android_packages_apps_SettingsIntelligence` | `2f2caa0a6524248bfefb63167c4bfcec9c83630b` | Found |

## Limits

This confirms only these six GitHub commit objects are currently retrievable. It does not validate all 287 GitHub-remote project entries, any of the 1,143 AOSP-remote entries, the complete `repo sync`, build reproducibility, or hardware compatibility.

The manifest is a generic Android 14/LineageOS source snapshot. Device-specific SM-T510 inputs, kernel/vendor images, firmware provenance, and the upstream staging process remain separate requirements. Do not treat this spot-check as build approval.

No source sync, build, signing, flashing, or release was performed. NiagaraOS build remains disabled.
