# SM-T510 Vendor Firmware and Wireless Dependency Audit

Date: 2026-12-27

## Scope and pinned inputs

This audit follows the Android 14 ARM64 baseline pinned by the upstream integration:
- Vendor tree: `oddhap/android_vendor_samsung_gta3xlwifi`
- Vendor revision: `29e8615b2f4af1da936bd791af45cd9632c286f7`
- Kernel tree: `oddhap/android_kernel_samsung_gta3xlwifi`
- Kernel revision: `669b9584e678ce5865ed38e04c24639082d78de1`

This is a source and metadata audit only. No kernel or ROM build was run and no tablet hardware test was performed.

## Important correction: Bluetooth is not simply absent from the kernel

The previous audit correctly noticed `# CONFIG_BT is not set` in the generic Linux Bluetooth subsystem, but that alone was an incomplete diagnosis.

The exact device defconfig also enables Samsung's separate WLBT stack:
- `CONFIG_SCSC_CORE=y`
- `CONFIG_SCSC_PLATFORM=y`
- `CONFIG_SCSC_WLBTD=y`
- `CONFIG_SCSC_BT=y`
- `CONFIG_SCSC_ANT=y`
- `CONFIG_SCSC_WLAN=y`

The kernel source contains the corresponding Samsung SCSC core and `scsc_bt` implementation under `drivers/misc/samsung/scsc/` and `drivers/misc/samsung/scsc_bt/`. The SCSC Bluetooth Kconfig defines `SCSC_BT` as a separate tristate depending on `SCSC_CORE`. The defconfig therefore selects Samsung's vendor-specific Bluetooth path even while the generic `CONFIG_BT` option is disabled.

This reconciles the apparent contradiction at source-config level. It does **not** prove the Android Bluetooth stack works at runtime.

## Bluetooth userspace and firmware evidence

The pinned T510 vendor tree contains:
- `bin/hw/android.hardware.bluetooth@1.0-service`
- `lib/hw/android.hardware.bluetooth@1.0-impl.so`
- `lib/libbt-vendor.so`
- Samsung Bluetooth vendor libraries for Bluetooth 2.0, A2DP and A2DP sink
- `etc/init/android.hardware.bluetooth@1.0-service.rc`, which starts the HCI HAL service and declares both the standard HCI interface and Samsung's `ISehBluetooth` interface
- `etc/init/wifi_slsi.rc`, which sets permissions on `/sys/module/scsc_bt/` parameters and starts `/vendor/bin/wlbtd`
- WLBT firmware/configuration assets under `etc/wifi/`, including `mx140_bt.hcf` and MX140 firmware variants

The vendor init script's references to `/sys/module/scsc_bt`, `/sys/module/scsc_mx`, and `/vendor/bin/wlbtd` connect the Android vendor services to the Samsung kernel WLBT implementation. This is materially stronger evidence than the earlier VINTF/profile-only evidence.

Remaining Bluetooth checks:
1. Confirm the exact kernel build actually emits and boots the SCSC core, platform, MX and BT components with the selected config.
2. Confirm the expected MX140 firmware variant and HCF configuration are selected for this T510 hardware.
3. Confirm the vendor HAL service, `libbt-vendor`, `wlbtd`, permissions, SELinux policy and Android 14 Bluetooth framework interoperate.
4. Physically test discovery, pairing, A2DP playback, AVRCP controls, reconnect after reboot and suspend/resume.

**Status: source path identified; runtime Bluetooth support remains unverified.** Do not advertise Bluetooth audio as working until these checks pass on the SM-T510.

## Wi-Fi driver and firmware evidence

The same exact kernel defconfig enables:
- `CONFIG_CFG80211=y`
- `CONFIG_SCSC_CORE=y`
- `CONFIG_SCSC_PLATFORM=y`
- `CONFIG_SCSC_WLAN=y`
- `CONFIG_SCSC_WLAN_ANDROID=y`

It does not enable the in-tree Broadcom `CONFIG_BRCMFMAC` driver or `CONFIG_MAC80211`. The kernel source includes Samsung SCSC/WLAN implementation files. This points to the Samsung SCSC WLBT stack, not the generic Broadcom/mac80211 route.

The T510 vendor tree includes:
- Samsung Wi-Fi HAL services and Samsung supplicant/hostapd libraries
- `etc/init/wifi_slsi.rc` and `etc/init/wifi.rc`
- `etc/wifi/mx140.bin`, `mx140_t.bin`, WLAN HCF configuration files and supporting calibration/configuration assets
- `etc/wifi/platform.txt`, identifying the platform string as `lassen_tab_a3_2018_11`
- `etc/init/wifi.rc`, which sets `wlan0` as the interface and prepares vendor Wi-Fi state and permissions

The SCSC WLAN kernel configuration, vendor HAL/init services and MX140 firmware/configuration form a plausible end-to-end source dependency chain. Actual association, hotspot, suspend/resume and regulatory behaviour still require physical testing.

**Status: driver family and vendor firmware/configuration path identified; runtime Wi-Fi support remains unverified.**

## Vendor provenance and redistribution

The vendor repository README identifies `proprietary/` as extracted from Samsung T510 firmware `T510XXU5CWA1 / T510OXM5CVG2` (Android 11, ARM32 vendor ABI, VNDK 30). It explicitly states that the binaries remain subject to their original owners' terms and that the repository does not grant an open-source license to Samsung/vendor blobs.

The Android 14 ARM64 integration script does not simply use this file dump as a complete vendor image. It begins from a separate stock vendor image, then copies a selected set of donor files from an SM-A305GT firmware tree, changing ABI properties and selected vendor configuration. The donor selection is read from a generated `donor-summary.json` artifact. That generated selection report is not present in the reviewed build-script source, so this source review cannot conclusively say whether any Wi-Fi or Bluetooth firmware/HAL files are replaced by donor files in the resulting hybrid image.

The hybrid vendor script does checksum and metadata checks, but its own report sets `hardware_tested: false`. Its checks do not establish wireless hardware compatibility or blob redistribution permission.

Do not copy vendor blobs, donor firmware, private release assets or extracted firmware into the NiagaraOS repository or public releases without confirming provenance, device compatibility and redistribution rights.

## Required next gates

1. Obtain and inspect the exact generated donor selection report used for the candidate vendor image. Classify every selected Wi-Fi/Bluetooth-related path by origin (T510 stock or A305GT donor), hash and reason for inclusion.
2. Verify the built kernel's final `.config` and output artifacts contain the required SCSC WLBT/WLAN support. Do not infer this solely from a checked-in defconfig.
3. Trace the boot-time firmware selection and service startup on the candidate image.
4. Review SELinux denials, VINTF compatibility and Android 14 HAL compatibility.
5. Run physical Wi-Fi and Bluetooth tests on the exact SM-T510 hardware.
6. Resolve proprietary redistribution/licensing before creating public NiagaraOS releases.

Until these gates are met, keep the NiagaraOS ROM build/release workflow disabled. This audit does not authorize enabling the build, merging the audit PR, or flashing any candidate image.

## Evidence links

- [Pinned T510 vendor tree](https://github.com/oddhap/android_vendor_samsung_gta3xlwifi/tree/29e8615b2f4af1da936bd791af45cd9632c286f7)
- [Vendor README and provenance](https://github.com/oddhap/android_vendor_samsung_gta3xlwifi/blob/29e8615b2f4af1da936bd791af45cd9632c286f7/README.md)
- [Pinned T510 kernel defconfig](https://github.com/oddhap/android_kernel_samsung_gta3xlwifi/blob/669b9584e678ce5865ed38e04c24639082d78de1/arch/arm64/configs/exynos7885-gta3xlwifi_defconfig)
- [Samsung SCSC core Kconfig](https://github.com/oddhap/android_kernel_samsung_gta3xlwifi/blob/669b9584e678ce5865ed38e04c24639082d78de1/drivers/misc/samsung/scsc/Kconfig)
- [Samsung SCSC Bluetooth Kconfig](https://github.com/oddhap/android_kernel_samsung_gta3xlwifi/blob/669b9584e678ce5865ed38e04c24639082d78de1/drivers/misc/samsung/scsc_bt/Kconfig)
- [Hybrid vendor integration script](https://github.com/oddhap/android_build_samsung_gta3xlwifi/blob/9453cb5c8d7bc4962946f75ddfe52fc193da6bc1/build-hybrid-vendor.py)
