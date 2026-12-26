# SM-T510 Kernel and Hardware Support Audit

Date: 2026-12-26

## Scope

Read-only review of the upstream kernel source pinned for the SM-T510 Android 14 ARM64 baseline:
- Repository: `oddhap/android_kernel_samsung_gta3xlwifi`
- Revision: `669b9584e678ce5865ed38e04c24639082d78de1`
- Device defconfig: `arch/arm64/configs/exynos7885-gta3xlwifi_defconfig`
- Device-tree overlay: `arch/arm64/boot/dts/exynos/dtbo/exynos7904-gta3xlwifi_common.dtsi`

No kernel was compiled and no hardware was changed.

## Findings

### 1. Kernel is a legacy 4.4.177 ARM64 kernel

The checked-in defconfig identifies Linux 4.4.177. The kernel README documents an older Android 11 build environment and an AArch64 Android GCC 4.9 toolchain. This is materially older than Android 14 userspace.

The Android 14 device integration therefore depends on compatibility workarounds and careful framework/kernel feature alignment. The device product configuration explicitly disables ART userfaultfd GC because the 4.4 kernel does not provide userfaultfd. It also disables project quota because the kernel/device combination does not support the required behavior.

### 2. Key kernel configuration limitations

The defconfig contains these notable settings:
- ARM64 and SMP enabled.
- SELinux enabled.
- Binder IPC enabled with binder, hwbinder and vndbinder devices.
- EXT4 and F2FS enabled, including filesystem encryption support.
- DM-crypt and DM-verity enabled.
- ION and Exynos ION enabled.
- `CONFIG_USERFAULTFD` disabled.
- `CONFIG_BLK_CGROUP` disabled.
- `CONFIG_BPF_SYSCALL` disabled.
- OverlayFS disabled.
- Virtualization/KVM disabled.

These are configuration facts, not a complete runtime capability test. Some Android features must be evaluated against the exact framework build and device-specific userspace.

### 3. Bluetooth kernel configuration is a serious unresolved inconsistency

The pinned defconfig explicitly has `# CONFIG_BT is not set`. This means the standard in-kernel Bluetooth subsystem is not enabled by this configuration.

The Android device tree contains a Bluetooth audio provider implementation and Android product properties that enable classic Bluetooth profiles. Those userspace pieces alone do not prove a functioning kernel Bluetooth controller/transport path.

Before NiagaraOS can claim Bluetooth pairing or wireless audio support, the exact kernel build configuration and any external/vendor Bluetooth transport implementation must be reconciled. This requires source inspection and physical testing. Until then, Bluetooth audio must be marked unverified, not advertised as working.

### 4. Audio hardware support is represented in the kernel configuration and device tree

The defconfig enables Samsung Exynos 7885 ASoC support, Samsung ABOX, COD3035X codec support, SMA1301 amplifier support and dual-speaker amplifier support.

The device-tree overlay references the COD3035X codec and audio routing. The regional overlay also describes SMA1301 amplifier nodes and speaker routes. This is evidence that the source contains a device-specific audio implementation path, not proof that every output path works in the Android 14 build.

The user-selected NiagaraOS audio scope is Bluetooth/wireless audio only. The kernel's built-in audio support is recorded for completeness, but it does not replace the missing Bluetooth kernel validation.

### 5. Charging and battery support is present in source configuration

The defconfig enables Samsung battery support, Samsung battery v2, battery notifier, CISD, and the S2MU005 charger driver. The device-tree overlay includes battery data and PMIC/charger-related nodes.

This suggests the kernel has a Samsung battery/charging implementation path. It does not establish that the proposed NiagaraOS two-second charging notification has been implemented. That notification remains an Android userspace feature to be designed and tested separately.

### 6. Device tree and kernel naming

The board uses the Exynos 7904 / universal7904 platform while the kernel defconfig is named `exynos7885-gta3xlwifi_defconfig`. The device tree includes Exynos 7904 GTA3XL Wi-Fi-specific overlay files. This naming reflects Samsung's shared Exynos 7885-family kernel platform conventions and should not be "corrected" by renaming the defconfig without evidence.

## NiagaraOS impact

1. Keep the exact pinned kernel revision and defconfig as reference inputs until their provenance and build reproducibility are established.
2. Add an explicit Bluetooth kernel audit gate. Resolve why `CONFIG_BT` is disabled despite Android-side Bluetooth audio code and profile declarations.
3. Verify the exact kernel artifact produced by the upstream Android 14 pipeline, rather than assuming a generic build of this repository is equivalent.
4. Do not change kernel configuration blindly to enable Bluetooth; controller transport, firmware, device tree, vendor services and ABI compatibility must all be checked together.
5. Keep NiagaraOS Bluetooth audio marked unverified until successful pairing, playback and reconnect tests on the SM-T510.
6. Treat battery/charging support and the two-second charging UI notification as separate layers: kernel charging status first, Android UI behavior second.

## Status

- Pinned kernel source revision identified.
- Legacy Linux 4.4.177 baseline confirmed.
- Defconfig limitations recorded.
- Samsung battery/charger support represented in source.
- Samsung Exynos audio codec/amplifier support represented in source.
- Bluetooth kernel configuration conflict identified.
- Kernel build: not run.
- Bluetooth hardware test: not performed.
- NiagaraOS build: not run.
- NiagaraOS flashable ZIP: not produced.

The NiagaraOS build workflow must remain disabled until the Bluetooth inconsistency, source pipeline, proprietary input provenance, and build reproducibility blockers are resolved.
