# Current versions and remaining work

**2026-11-29: connection-opportunity renewal deployed and renewal completed.** Check reachability/unlock every minute and retry automatically. Skip reissuance for 24 hours after success unless expiration is within a day. App/widget remain 0.5.33 / 67; new expiration is **December 6, 15:22 KST**. The Watch recorded scheduling its completion notice and the phone acknowledged the same new receipt. [Current renewal setup](CONNECTED_RENEWAL_EN.md).

**2026-11-25: Watch 0.5.33 / build 67 installed.** Custom notification-content handling and initial foreground snapshots are applied. The new process recorded Bluetooth restoration, connection and authentication without an app-launch command; registration and vehicle settings are preserved. The first OS trigger remains unknown. [Deployment and observation scope](DEPLOYMENT_0.5.33_EN.md).

**2026-11-24: Watch 0.5.32 / build 66 installed**; Android remains 0.6.23 / code 45. The developer channel recovered, original records were preserved and the update installed in place. App-owned state records background connection/authentication and preserved registration/vehicle settings. [Deployment](DEPLOYMENT_0.5.32_EN.md).

This installs [automatic vehicle-panel evidence](VEHICLE_EVIDENCE_0.5.32_EN.md) and [retained-panel cleanup](VEHICLE_PANEL_0.5.31_EN.md). The first-opening cause remains unresolved. The earlier November 23 deployment block is superseded by this installation.

The November 25 expiration was November 27 at 19:52 KST. Actual renewal on November 29 extended it to **December 6, 15:22 KST**. Renewal source and installation remain build 67. [Renewal notifications](RENEWAL_NOTIFICATIONS_0.5.29_EN.md).

[Watch 0.5.28 locked-callback and range-recovery improvements](RANGE_RECOVERY_0.5.28_EN.md). The preceding Android 0.6.22 update addressed connection resynchronization. [Investigation, changes and deployment](CONNECTION_RESYNC_0.6.22_EN.md).

[Android 0.6.20 retained-link/delivery-waiting change](CONNECTION_STATE_0.6.20_EN.md) · [Repeated radio recovery during passcode lock](LOCKED_RECOVERY_TEST_2026-11-18_EN.md). Installed Watch is now 0.5.33.

[한국어](CURRENT_STATUS_KO.md) · **English** · [Install and connect](QUICK_START_EN.md) · [All guides](README.md)

As of **2026-11-25 KST**. This page distinguishes current source, the owner's installation records, and published downloads. It does not report another user's installed version. “Current”, “failed”, and “complete” in version-specific investigations describe their historical snapshot.

## Downloads and source

| Component | Version / location |
| --- | --- |
| Android app | **0.6.23-local / code 45** — [WatchBridge-0.6.23.apk](https://github.com/mhj604/WatchBridge/releases/download/android-v0.6.23/WatchBridge-0.6.23.apk) |
| Watch app and vehicle widget source | **0.5.33 / build 67** — [local-ble source](https://github.com/mhj604/WatchBridge/tree/local-ble), `watch/FoldBridge.xcodeproj`. Owner installation is also build 67. |
| Source branches | `main`, `local-ble`, and `fix/watch-background-reconnect`. Documentation-only commits may retain the same app version. |
| APK release tag | `android-v0.6.23` names the release bundle. Its Android APK is 0.6.23, distinct from the Watch version. |
| Owner's installed Watch source | Build 67, source commit `4af189d` — notification-content handling and initial foreground snapshots applied. Panel cleanup, renewal receipts and notification settings remain preserved. |

Sign the watch source for your own Apple team/device. There is no universal signed watch download. **Update existing installations in place; retain the watch Bundle ID/team and Android signing key.** Visible branding is WatchBridge; `dev.foldbridge.*`, source paths, BLE UUIDs and stored keys remain stable to preserve registration.

## Behavior and observation scope

- Notifications travel directly over Galaxy–Watch BLE, without an iPhone relay or server. Vehicle service separately needs Galaxy internet and official MyHyundai authentication.
- Notifications predating reconnection authentication are not replayed. The watch app has no message inbox.
- Wattz/bring&T revisions of the same notification key do not alert repeatedly. SystemUI battery-protection/charge-limit notices are excluded from forwarding. This does not remove the original phone notifications.
- Read delivery, a display request and phone acknowledgement were recorded during passcode lock in actual background. On November 18, the owner reported automatic reconnection after physical return without the app appearing; lock state for that return was unspecified.
- On November 18, the passcode-locked watch automatically authenticated and resumed delivery after all three Galaxy Bluetooth interruptions of 30, 60 and 90 seconds, without opening the app or refreshing. First responsive samples arrived about 11, 5 and 10 seconds after enable requests. [Controlled conditions and REA evidence](LOCKED_RECOVERY_TEST_2026-11-18_EN.md).
- The following ten-minute observation retained authentication/delivery in all 21 samples, with zero additional native disconnections. Passcode lock was reconfirmed mid-observation. The final watch-file read failed on the Mac development tunnel and is distinguished from phone BLE records.
- All three subsequent physical range-loss/return cycles automatically restored authentication and reads without opening the app or refreshing. Disconnect totals progressed 3 → 4 → 5 → 6; final watch state was authenticated in actual background. [Round results and collection scope](PHYSICAL_RETURN_2026-11-18_EN.md).
- These three successes do not guarantee every environment/future range return or OS process-termination recovery. Additional multi-hour lock testing was excluded from this session at the owner’s request.

On November 20, the phone GATT service received no authentication requests while the watch repeatedly retried authentication. Version 0.6.22 adds unauthenticated-refresh server reopening and a read-delivery reauthentication hint. Both peers authenticated/read normally after installation, but the original stall had already cleared during temporary recovery; full execution coverage of the new recovery branches is not claimed. [Evidence and limits](CONNECTION_RESYNC_0.6.22_EN.md).

## Priorities and unfinished work

Version 0.6.22 also includes button-free automatic GATT recovery for the unclaimed stall: observed LE presence but no app requests for 90 seconds, excluding authenticated links. Because temporary recovery cleared the original stall first, execution of this new automatic path against the same stalled condition remains unobserved.

| Item | Status / next direction |
| --- | --- |
| Documentation version drift | Current guides use this page; historical records are separate. |
| Connection persistence/recovery | **Physical returns: 3/3 succeeded.** Three controlled radio interruptions and a subsequent ten-minute observation also passed. Investigate any new symptoms using app-owned records while retaining registration. |
| Multi-hour passcode lock | **Added back to remaining work.** Check whether authentication and new-notification delivery persist or automatically recover after several hours/overnight passcode lock, without opening the app or refreshing. This differs from the ten-minute observation; no additional test has been performed yet. |
| Free automatic signing renewal | **Connection-opportunity retries applied; renewal succeeded.** One-minute checks with a 24-hour post-success issuance interval. Watch-internet-only renewal without a Mac remains unavailable. [Current setup](CONNECTED_RENEWAL_EN.md). |
| Unexpected main-screen display | **Build 67 installed; initial cause under investigation.** Notification-content handling and initial foreground snapshots are applied. Complete resolution is not established. [Deployment and remaining scope](DEPLOYMENT_0.5.33_EN.md). |

Restoration after OS process termination is an untested reference condition, not a newly discovered fault, and is excluded from the agreed required task list.

**Stop connection** disables the phone service and automatic recovery. Press **Connect watch** to start using it again. **Refresh connection** requests saved-peer recovery while the service is enabled. **Unpair is not ordinary recovery.** Initial location-session preparation after installation is distinct from everyday reconnection.

Use REA and app-owned records for investigation. Do not collect system logs, request administrator passwords, issue vehicle commands or reset registration. Raw device records are not published.

## Reading history

The [changelog](../CHANGELOG.en.md) preserves version history. [0.5.24 read delivery](REA_0.5.24_EN.md), [0.5.25 charging filter](QUIET_BACKGROUND_0.5.25_EN.md), and [0.5.26 display records](DISPLAY_INVESTIGATION_0.5.26_EN.md) describe individual changes; their older APK links are not current installation instructions.
