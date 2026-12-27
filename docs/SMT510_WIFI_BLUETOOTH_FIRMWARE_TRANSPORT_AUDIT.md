# SM-T510 Wi-Fi and Bluetooth Firmware/Transport Audit

Date: 2026-12-27

## Scope and pinned inputs

This audit reads the Android 14 ARM64 baseline inputs at the exact revisions recorded in the NiagaraOS source lock:

- Device tree: `oddhap/android_device_samsung_gta3xlwifi`, `e6ef2fedeabe88b28d1899d4f865a05639c4c7ec`
- Kernel: `oddhap/android_kernel_samsung_gta3xlwifi`, `669b9584e678ce5865ed38e04c24639082d78de1`
- Vendor tree: `oddhap/android_vendor_samsung_gta3xlwifi`, `29e8615b2f4af1da936bd791af45cd9632c286f7`

This is a source inspection only. No kernel build, ROM build, tablet test, Bluetooth pairing test, Wi-Fi association test, or audio playback test was performed.

## Wi-Fi findings

The kernel defconfig enables the Samsung SCSC WLAN path:

- `CONFIG_CFG80211=y`
- `CONFIG_SCSC_CORE=y`
- `CONFIG_SCSC_PLATFORM=y`
- `CONFIG_SCSC_WLAN=y`
- `CONFIG_SCSC_WLAN_ANDROID=y`
- `CONFIG_SCSC_WLAN_KEY_MGMT_OFFLOAD=y`
- `CONFIG_SCSC_WLAN_MAC_ADDRESS_FILENAME="/efs/wifi/.mac.info"`

The same config disables generic `MAC80211`; this is expected for the device's Samsung SCSC driver stack and should not be mistaken for absence of Wi-Fi support.

The vendor tree contains the Samsung Wi-Fi HAL/service components and configuration, including:

- `android.hardware.wifi@1.0-service`
- `vendor.samsung.hardware.wifi@2.0-service`
- `vendor.samsung.hardware.wifi.supplicant@3.0`
- SCSC Wi-Fi init files `wifi_slsi.rc`, `wifi.rc`, `wlan_common_rc`, and `wlan_vendor_rc`
- Firmware/configuration under `proprietary/etc/wifi/`, including MX140 family files and WLAN HCF configuration.

The device init config sets `wifi.interface=wlan0` and creates the vendor Wi-Fi state directories. The kernel config selects the SCSC firmware location as `/system/etc/wifi`; the vendor tree also has a `/vendor/etc/wifi` configuration directory. The build's actual copy/mount arrangement must be checked in a real assembled image before assuming every required firmware file is visible at the kernel's selected path.

Assessment: the source tree contains a coherent Samsung SCSC Wi-Fi driver and userspace stack. This is encouraging source evidence, not proof that Wi-Fi works in the Android 14 build. Runtime verification still needs to check firmware loading, wlan0 creation, scan, association, DHCP, reconnect, hotspot if required, and SELinux denials.

## Bluetooth findings

The earlier kernel audit correctly observed that generic Linux Bluetooth is disabled:

- `# CONFIG_BT is not set`

However, the exact same defconfig enables Samsung's separate proprietary SCSC Bluetooth transport:

- `CONFIG_SCSC_CORE=y`
- `CONFIG_SCSC_BT=y`
- `CONFIG_SCSC_ANT=y`
- `CONFIG_SCSC_WLBTD=y`

The kernel source contains a dedicated `drivers/misc/samsung/scsc_bt/` implementation. Its Kconfig describes it as the SCSC MX Bluetooth support; its Makefile builds the `scsc_bt` driver when `CONFIG_SCSC_BT` is enabled. The source includes HCI-over-shared-memory handling. Therefore, the generic `CONFIG_BT` being disabled is not by itself proof that this Samsung-specific Bluetooth route is absent. It is a distinct vendor transport design and must be evaluated with its matching vendor stack.

The vendor tree contains:

- `android.hardware.bluetooth@1.0-service` and its init service declaration
- Samsung `vendor.samsung.hardware.bluetooth@2.0` service/library components
- `wlbtd`, launched by the SCSC init file
- Bluetooth configuration and MX140 firmware support files, including `mx140_bt.hcf`
- Wi-Fi/Bluetooth combo-chip firmware/configuration files in the MX140 family directory.

The device manifest declares the standard Bluetooth HCI HAL and Samsung Bluetooth HAL. The device product configuration enables classic A2DP source and AVRCP target profiles, while disabling newer LE Audio and HFP profile flags for this legacy path. Device init creates `/data/vendor/bluetooth`.

Assessment: the earlier concern needs refinement. The source has a plausible Samsung-specific WLBT/Bluetooth implementation despite `CONFIG_BT` being disabled. This is a meaningful positive finding for the user's Bluetooth-headphone-only audio requirement. Nevertheless, successful Bluetooth discovery, pairing, A2DP routing, playback, suspend/resume and reconnect remain unverified. Presence of a HAL, firmware file, or kernel driver does not prove the complete end-to-end path works in this Android 14 build.

## NiagaraOS integration requirements

1. Keep the exact pinned kernel, device, and vendor revisions together until a controlled build proves compatibility.
2. Do not simply turn on generic `CONFIG_BT`; first preserve and validate the device's Samsung SCSC Bluetooth architecture.
3. Verify the MX140 Bluetooth and WLAN firmware/configuration files are installed at the paths expected by the kernel and vendor services in the final image.
4. Inspect the final kernel config and produced modules/built-ins to confirm `SCSC_CORE`, `SCSC_BT`, `SCSC_WLAN`, and required platform support are actually present.
5. On a test device, validate Bluetooth scanning, pairing, A2DP playback to headphones, reconnect after reboot, and suspend/resume. Validate Wi-Fi scan, connection, DHCP and reconnect separately.
6. Review redistribution rights and provenance for all proprietary vendor binaries and firmware. Do not copy or publish proprietary blobs into NiagaraOS artifacts without a clear lawful basis.
7. Keep the NiagaraOS build workflow disabled until the complete source/staging pipeline and proprietary input provenance are resolved.

## Current status

- Wi-Fi source stack: present; runtime unverified.
- Samsung-specific Bluetooth transport: present in source and enabled in defconfig; runtime unverified.
- Bluetooth headphones/A2DP: intended and plausible from source configuration; not confirmed working.
- NiagaraOS build: not run.
- Flashable NiagaraOS ZIP: does not exist yet.
