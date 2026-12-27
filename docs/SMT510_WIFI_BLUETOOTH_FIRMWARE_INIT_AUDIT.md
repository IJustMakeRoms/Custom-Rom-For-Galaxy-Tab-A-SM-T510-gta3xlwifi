# SM-T510 Wi-Fi and Bluetooth Firmware/Initialization Audit

Date: 2026-12-27

## Scope and pinned inputs

This review inspects the Android 14 ARM64 baseline device tree at
`oddhap/android_device_samsung_gta3xlwifi`, commit
`e6ef2fedeabe88b28d1899d4f865a05639c4c7ec`, and kernel
`oddhap/android_kernel_samsung_gta3xlwifi`, commit
`669b9584e678ce5865ed38e04c24639082d78de1`.

This is a source inspection only. No kernel or ROM build, boot, Bluetooth pairing,
Wi-Fi association, or audio playback test was performed.

## Wi-Fi findings

The pinned kernel config enables the Samsung SCSC/Maxwell Wi-Fi stack:
- `CONFIG_CFG80211=y`
- `CONFIG_SCSC_CORE=y`
- `CONFIG_SCSC_PLATFORM=y`
- `CONFIG_SCSC_WLAN=y`
- `CONFIG_SCSC_WLAN_ANDROID=y`
- `CONFIG_SCSC_CORE_FW_LOCATION="/system/etc/wifi"`
- `CONFIG_SCSC_WLBT_CONFIG_PLATFORM="lassen_univ"`

The kernel source contains the Samsung SCSC WLAN driver and its platform/core
components. The device tree creates `/data/vendor/wifi` and
`/data/vendor/wifi/wpa` with Wi-Fi ownership and restores labels.

This is stronger evidence than a generic cfg80211-only configuration: a device
specific Samsung WLAN driver path is compiled into the selected kernel config.
However, it does not prove that the required firmware/configuration files are
present in the staged vendor/system images, that the SDIO/platform device
initializes, or that Wi-Fi works at runtime. Firmware provenance and exact file
availability must be checked against the legally usable SM-T510 stock inputs.

## Bluetooth findings

The kernel configuration contains:
- `# CONFIG_BT is not set`
- `CONFIG_SCSC_BT=y`
- `# CONFIG_SCSC_BT_BLUEZ is not set`
- `CONFIG_SCSC_CORE=y`

The source tree contains Samsung's `drivers/misc/samsung/scsc_bt` transport
module. Its optional `SCSC_BT_BLUEZ` component implements a bridge that
registers a Linux HCI device using the standard Bluetooth HCI core. That bridge
is not enabled by the pinned defconfig. The standard Linux Bluetooth core is
also disabled by `CONFIG_BT`.

The device tree nevertheless declares Android's
`android.hardware.bluetooth@1.0::IBluetoothHci/default`, Samsung's
`vendor.samsung.hardware.bluetooth@2.0::ISehBluetooth/default`, and sets
classic Bluetooth profile properties including A2DP source and AVRCP target.
It also contains a Bluetooth audio provider implementation.

Interpretation: the Samsung-specific SCSC Bluetooth transport exists in source,
but the currently selected config does not enable the standard HCI/BlueZ path.
The vendor HAL may use Samsung's proprietary interface, but this source audit
does not establish that its expected device nodes, firmware, services, and
kernel options are all correctly staged and compatible. Therefore Bluetooth
pairing and Bluetooth headphone audio remain unverified and must not be
advertised as working.

Do not simply flip `CONFIG_BT` or `CONFIG_SCSC_BT_BLUEZ` without tracing the
stock vendor HAL's expected transport and confirming dependencies, firmware,
device-tree wiring, init services, and build compatibility.

## Firmware and initialization status

The device tree's `init.exynos7904.rc` creates vendor data directories for Wi-Fi
and Bluetooth. This is directory setup only, not proof that the WLBT controller
is powered, firmware is loaded, or userspace services are started correctly.

The selected kernel config points SCSC firmware discovery at
`/system/etc/wifi`. A complete next-stage audit must enumerate the exact
firmware/config files from a permitted stock SM-T510 image, compare hashes and
permissions, inspect the matching vendor init scripts and service definitions,
and check whether the upstream staging process carries those files into the
final images. No firmware blobs are copied or redistributed by this report.

## NiagaraOS decisions

1. Keep the NiagaraOS build workflow disabled.
2. Keep Bluetooth headphone support marked **unverified**, not working.
3. Keep Wi-Fi marked **source-configured, runtime-unverified**.
4. Do not add proprietary firmware from unrelated donor devices.
5. Resolve the Samsung SCSC BT versus standard HCI/HAL integration before
   attempting a build intended to support Bluetooth audio.
6. Require an actual device test for Wi-Fi association, Bluetooth pairing,
   A2DP playback, reconnect after reboot, and suspend/resume.

## Evidence links

- Device tree pinned revision:
  https://github.com/oddhap/android_device_samsung_gta3xlwifi/tree/e6ef2fedeabe88b28d1899d4f865a05639c4c7ec
- Kernel pinned revision:
  https://github.com/oddhap/android_kernel_samsung_gta3xlwifi/tree/669b9584e678ce5865ed38e04c24639082d78de1
- Samsung SCSC BT Kconfig:
  https://github.com/oddhap/android_kernel_samsung_gta3xlwifi/blob/669b9584e678ce5865ed38e04c24639082d78de1/drivers/misc/samsung/scsc_bt/Kconfig
- Samsung SCSC BT BlueZ bridge:
  https://github.com/oddhap/android_kernel_samsung_gta3xlwifi/blob/669b9584e678ce5865ed38e04c24639082d78de1/drivers/misc/samsung/scsc_bt/scsc_bluez.c
