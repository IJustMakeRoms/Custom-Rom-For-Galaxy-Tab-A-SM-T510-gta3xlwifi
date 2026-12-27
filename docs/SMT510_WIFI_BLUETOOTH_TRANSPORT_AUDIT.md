# SM-T510 Wi-Fi and Bluetooth Transport Audit

Date: 2026-12-27

## Scope

Read-only inspection of:
- Device tree `oddhap/android_device_samsung_gta3xlwifi` at `e6ef2fedeabe88b28d1899d4f865a05639c4c7ec`
- Kernel `oddhap/android_kernel_samsung_gta3xlwifi` at `669b9584e678ce5865ed38e04c24639082d78de1`
- Device defconfig `arch/arm64/configs/exynos7885-gta3xlwifi_defconfig`

No source was built and no hardware was changed.

## Bluetooth findings

1. The exact kernel defconfig has `# CONFIG_BT is not set`. The standard Linux Bluetooth subsystem is therefore not enabled by this configuration.
2. The device VINTF manifest declares the Android HIDL `android.hardware.bluetooth@1.0::IBluetoothHci/default` service and Samsung's vendor Bluetooth HAL.
3. The device product enables classic A2DP source and AVRCP target profile properties.
4. The device tree's `btaudio/` implementation registers an Android Bluetooth audio provider and implements the audio-side stream/HAL interface. This is an audio routing/provider layer; it is not a Bluetooth controller driver or HCI transport.
5. The init script creates `/data/vendor/bluetooth`, but this is only a data directory and does not establish controller bring-up.
6. The inspected device-tree path listing did not expose a clearly named Bluetooth firmware/transport driver or firmware payload. The vendor HAL and proprietary firmware dependencies need deeper source and image inspection.

**Conclusion:** Bluetooth pairing and wireless audio are blocked as a release claim until the kernel/controller transport mismatch is resolved. Do not simply toggle `CONFIG_BT` without confirming the exact controller, UART/SDIO transport, firmware, device-tree wiring, vendor HAL compatibility, and module build. Then test pairing, A2DP playback, disconnect/reconnect and cold boot on the SM-T510.

## Wi-Fi findings

1. The kernel defconfig enables `CONFIG_CFG80211=y` and `CONFIG_WLAN=y`.
2. It does not enable the in-tree Broadcom `CONFIG_BRCMFMAC` driver.
3. The device init script creates `/data/vendor/wifi` and its WPA subdirectory, but this is only directory setup.
4. The device VINTF manifest includes Samsung's vendor Wi-Fi supplicant HAL declaration.
5. The inspected device-tree file list does not by itself identify the complete Wi-Fi driver, firmware, calibration/NVRAM, or module-loading chain. These may be provided by Samsung vendor components or another out-of-tree driver and must be traced from the exact vendor image and boot logs.

**Conclusion:** Wi-Fi source configuration has generic cfg80211/WLAN support, but the exact working device driver and firmware chain are not proven by these files. Do not claim Wi-Fi is validated from these config flags alone.

## NiagaraOS impact and next gates

- Keep Bluetooth wireless audio marked **unverified / blocked**.
- Trace the exact vendor HAL binaries, firmware filenames, controller transport, init service definitions, kernel modules and device-tree nodes from the pinned vendor image and upstream build staging report.
- Trace Wi-Fi driver/module name, firmware, calibration data, permissions, init loading and supplicant integration.
- Compare the source tree against the exact SM-T510 stock firmware contents, without committing proprietary blobs or firmware to the public repository unless redistribution rights are clear.
- After a reproducible kernel/device build, physically test Wi-Fi association, throughput and reconnect; and Bluetooth pairing, A2DP playback and reconnect.
- No kernel build, NiagaraOS build, or hardware test was performed during this audit.

The NiagaraOS build workflow must remain disabled until these transport and firmware dependencies, vendor provenance, and build reproducibility are resolved.
