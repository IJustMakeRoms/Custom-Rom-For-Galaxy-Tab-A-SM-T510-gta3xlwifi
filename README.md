# NiagaraOS for Samsung Galaxy Tab A 10.1 (2019, SM-T510)

[![Build Status](https://shields.io)](https://github.com)
[![Latest Release](https://shields.io)](https://github.com)
![Android 14](https://shields.io)
![Device](https://shields.io)

Automated GitHub Actions builder for a custom **Android 14 (LineageOS 21.0)** ROM tailored to the **Samsung Galaxy Tab A 10.1 Wi-Fi (`SM-T510` / `gta3xlwifi`)**.

---

## ✨ Features
* **Base OS:** LineageOS 21.0 (Android 14) compiled from source for Exynos 7904 (`gta3xlwifi`).
* **Default Launcher:** Pre-installed **Niagara Launcher** configured as the privileged system home screen (`Trebuchet` replaced).
* **Custom Boot Animation:** Procedural `1200×1920 @ 30fps` **NiagaraOS** boot animation featuring color-shifting ribbons, a 360° spin, ribbon lock-in, cascading Niagara drops, and a pulsing **NiagaraOS** splash screen.
* **Standard Setup Wizard:** Preserves the clean default setup flow (transitions seamlessly to Google Setup Wizard when flashed with NikGapps).
* **Google Apps Ready:** Automatically fetches **NikGapps Core (Android 14 / ARM64)** and attaches it to the GitHub Release alongside the compiled ROM.

---

## 📁 Repository Structure
```text
.
├── .github/
│   └── workflows/
│       └── build-rom.yml    # Automated build, customization & release pipeline
├── gta3xlwifi.xml           # Local manifest for SM-T510 device, kernel & vendor trees
└── README.md                # Project documentation & flashing guide
```

---

## 🚀 How to Build
1. **Fork or clone** [this repository](https://github.com) as a **public** GitHub repository (required for free GitHub Actions runner minutes).
2. Go to the **[Actions](https://github.com)** tab.
3. Select **Build SM-T510 Android 14 NiagaraOS + NikGapps ROM** from the left sidebar.
4. Click **Run workflow** → **Run workflow**.
5. Wait **2.5 to 4 hours** for the runner to sync, compile, and package the build.
6. Download both `.zip` files from the **[Releases](https://github.com)** section:
   * `lineage-21.0-*-UNOFFICIAL-gta3xlwifi.zip`
   * `NikGapps-core-arm64-14.zip`

---

## 📲 Installation Guide (SM-T510)
> **⚠️ Disclaimer:** Unlocking your bootloader and flashing custom firmware voids your warranty, trips Samsung Knox (`0x1`), and permanently erases all internal data on your tablet. Back up all photos, documents, and accounts before beginning.

### Part 1: Verify Hardware & Prepare Files
1. Confirm your exact model number in **Settings → About tablet → Model name**. It must be **SM-T510** (`gta3xlwifi` Wi-Fi model). Do **not** flash this on LTE variants (`SM-T515`).
2. Charge your tablet to at least **70% battery** so it does not shut down mid-flash.
3. Use a reliable **USB-C data cable** connected directly to a Windows PC (avoid unpowered USB hubs).
4. Download and install the latest **Samsung USB Drivers** on your Windows PC.
5. Download **Odin3 (v3.14.4 or newer)** and extract it to a folder on your PC desktop.
6. Download the official **TWRP Recovery `.tar`** image for `gta3xlwifi` from [twrp.me](https://twrp.me).
7. Download the disabled `vbmeta.tar` image for Exynos 7904 if required by your TWRP build to prevent `vbmeta` verification bootloops.
8. Download both release files from the **[Releases](https://github.com)** page:
   * `lineage-21.0-*-UNOFFICIAL-gta3xlwifi.zip`
   * `NikGapps-core-arm64-14.zip`
9. Copy both `.zip` files onto an **external microSD card** or a **USB-OTG flash drive** (recommended, as formatting `/data` wipes internal storage).

### Part 2: Unlock the Bootloader (Skip if Already Unlocked)
10. On your tablet, open **Settings → About tablet → Software information**.
11. Tap **Build number** 7 times rapidly until you see *"Developer mode has been turned on"*.
12. Return to **Settings → Developer options** and toggle on **OEM unlocking** (connect to Wi-Fi first if the toggle is hidden).
13. Power off your SM-T510 completely and wait 5 seconds.
14. Hold **Volume Up + Volume Down** simultaneously, and while holding both buttons, plug the USB-C cable into your PC.
15. Release the buttons when the teal **Warning / Download Mode** splash screen appears.
16. **Long-press Volume Up** (hold for ~5 seconds) to enter the **Device Unlock Mode** confirmation screen.
17. Press **Volume Up** once to confirm unlocking the bootloader.
18. Your tablet will automatically wipe all user data and reboot into stock One UI.
19. Complete the initial Wi-Fi setup quickly and verify in **Developer options** that **OEM unlocking** is grayed out and toggled ON.

### Part 3: Flash TWRP Custom Recovery via Odin
20. Power off your SM-T510 completely again.
21. Hold **Volume Up + Volume Down** and connect the USB-C cable to your PC to enter **Download Mode**.
22. Press **Volume Up** once to bypass the warning screen and enter the active **Downloading...** screen.
23. Launch **Odin3.exe** as Administrator on your Windows PC.
24. Verify that the **ID:COM** box in Odin turns blue and displays a port number (e.g., `COM4`).
25. Click the **Options** tab in Odin and **uncheck Auto Reboot** (leaving **F. Reset Time** checked).
26. Click the **AP** button in Odin and select your `twrp-*-gta3xlwifi.img.tar` file.
27. *(Optional)* If using a patched `vbmeta.tar`, click **USERDATA** (or **CP**) and load `vbmeta.tar`.
28. Click **Start** in Odin and wait until the status box turns green and displays **PASS!**.
29. Unplug the USB-C cable from your tablet.
30. Immediately hold **Power + Volume Down** for ~7 seconds until the screen goes black, then **instantly switch to holding Power + Volume Up** before the Samsung logo appears.
31. Keep holding **Power + Volume Up** until the **Team Win Recovery Project (TWRP)** splash screen loads.
32. Swipe right on **Swipe to Allow Modifications** on TWRP's welcome screen.

### Part 4: Wipe & Format Partitions in TWRP
33. Tap **Wipe** on the TWRP main menu.
34. Tap **Format Data** (bottom right button), type `yes` on the keyboard, and press the blue checkmark.
35. Wait for TWRP to finish removing Samsung's stock file-based encryption from `/data`.
36. Tap **Back** twice to return to the TWRP main menu.
37. Tap **Reboot → Recovery** so TWRP remounts the newly formatted `/data` partition cleanly.
38. Once TWRP reloads, tap **Wipe → Advanced Wipe**.
39. Check the boxes for **Dalvik / ART Cache**, **Cache**, **System**, and **Data** (do **not** check Micro SDCard or USB-OTG).
40. Swipe right on **Swipe to Wipe** and wait for completion.

### Part 5: Flash NiagaraOS ROM & NikGapps
41. Return to the TWRP main menu and tap **Install**.
42. Tap **Select Storage** at the bottom and choose **Micro SDCard** or **USB-OTG** (wherever you placed your `.zip` files).
43. Tap `lineage-21.0-*-UNOFFICIAL-gta3xlwifi.zip`.
44. Swipe right on **Swipe to confirm Flash** and wait 2–4 minutes while the Android 14 system image installs.
45. Once the ROM finishes flashing, tap the **Home** button (do **not** reboot yet).
46. Tap **Install** again and select `NikGapps-core-arm64-14.zip` *(skip steps 46–48 if you want a pure de-Googled ROM without Play Services)*.
47. Swipe right on **Swipe to confirm Flash** and wait for NikGapps to install Google Play Services and the Google Setup Wizard.
48. *(Optional)* If you want root access, flash `Magisk-v*.apk` (renamed to `.zip`) right after NikGapps.
49. Tap **Wipe Cache/Dalvik** if prompted, then tap **Reboot System**.
50. If TWRP asks to install the **TWRP App**, tap **Do Not Install**.

### Part 6: First Boot & NiagaraOS Setup
51. Watch your custom **NiagaraOS** boot animation play out (color-shifting spin, ribbon lock-in, cascading drops, and pulsing **NiagaraOS** splash).
52. Allow **3 to 5 minutes** for the very first boot while Android builds its ART runtime caches.
53. Complete the standard **Android / Google Setup Wizard** (connect to Wi-Fi, sign in to your Google account, and configure screen lock).
54. Once setup finishes, your tablet will launch directly into **Niagara Launcher** as the default system home screen.
55. Open **Niagara Settings → Look → App icon size** and adjust icon scaling to fit the 10.1-inch landscape/portrait tablet screen comfortably.
56. Enjoy **NiagaraOS** on your Galaxy Tab A SM-T510!

### Part 7: Troubleshooting Common Issues
57. **Stuck on boot animation for >10 minutes:** Boot back into TWRP (**Power + Volume Down** to force restart, then **Power + Volume Up**), perform **Wipe → Format Data** (`yes`), and reboot.
58. **Error 70 / Insufficient storage in `/system` when flashing NikGapps:** Ensure you are using **NikGapps Core** (`NikGapps-core-arm64-14.zip`) rather than Full/Stock, as the SM-T510 has a fixed `/system` partition size.
59. **Tablet boots back into stock recovery instead of TWRP:** Make sure **Auto Reboot** was unchecked in Odin and that you switched from **Volume Down** to **Volume Up** the exact millisecond the screen turned black.


## 🌊 Niagara Settings

The `niagara-settings/` directory contains the first NiagaraOS Settings companion app. It is integrated into the ROM build as the `NiagaraSettings` Android package.

Current app features:
* NiagaraOS-branded Settings home screen.
* Four selectable accent colours, saved locally on the tablet.
* Device information: model, device codename, Android version/API level, build number and security patch.
* Installed as a separate app; it does not replace or modify the standard Android Settings app.

**Development status:** source code and build integration are committed on the `feature/niagara-settings` branch. This app and the full ROM have not yet been compiled or tested on an SM-T510.
