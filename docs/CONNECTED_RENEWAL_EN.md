# Automatic renewal whenever the Mac can reach the Watch

> Superseded by **one daily run at 2 PM** at the owner's subsequent request. The minute schedule below is historical. [Current schedule and command](DAILY_RENEWAL_EN.md).

On 2026-11-29, the owner's Friday-only weekly job was replaced with **one-minute connection checks**. Codex and a manual renewal button are unnecessary. Watch app/widget remain **0.5.33 / build 67**, Android **0.6.23 / code 45**.

## Behavior

- Start at user login and check renewal eligibility every 60 seconds while the Mac is awake. When renewal is needed, read actual developer connectivity and unlock state before renewing. This is periodic availability checking, not a USB-event listener or execution while the Mac is powered off.
- Keep the 168-hour renewal window. Skip reissuance for 24 hours after successful installation, so minute checks do not cause minute builds. Bypass that limit when expiration is within 24 hours.
- Retry absent/locked devices at the next check. Reuse an already-issued candidate; resume pending completion-notice delivery or background launch independently.
- Retain the six-hour build retry backoff. Xcode account or keychain approval, when required, must be handled by the user on the Mac.
- Availability checks do not prevent idle sleep. Only a reachable/unlocked device starting actual work acquires an assertion tied to the runner process lifetime.
- Install in place with unchanged bundle/team and the committed source matching the installed version. Preserve registration, keys and vehicle assignments. Do not repeatedly use `--force`.

## Setup

On a Mac with an existing renewal config:

```sh
python3 tools/install-watch-weekly-renew.py --mode connected --check-interval 60 --minimum-renew-hours 24
```

Retain the historical `weekly` filename/LaunchAgent label to replace, rather than duplicate, the old job. The actual mode is `connected`, with `StartInterval=60` and `RunAtLoad=true`; the Friday restriction is removed. The installer refuses to interrupt an active renewal.

Only use `--mode weekly --weekday 5 --hour 16 --minute 0` to restore weekly scheduling. `--remove` removes only the job. Personal state, profiles and task output stay in `~/Library/Application Support/FoldBridge/AutoRenew/`.

## Actual renewal

The first automatic run issued signatures, installed in place, delivered the completion receipt and launched with `--no-activate`, ending as **`renewed`**. Installation completed at 15:22 KST on 2026-11-29; the earliest new profile expiration is **2026-12-06 15:22:31 KST**. The old expiration was November 27 at 19:52; that run had failed at developer connectivity.

REA app state `ev_b15297c5a25fca5704abe149929e06e5220860065f3d77cea40678661951a3fd` recorded build 67 in authenticated background, Watch completion-notice scheduling and the phone's acknowledgement of the new receipt. This does not prove the owner saw the physical notifications. A later `not_due` check does not undo success; read installed expirations and the receipt together. Raw evidence stays local.

This does not renew using only Watch internet, remove free-account expiration, or work without the Mac. No system logs, administrator password, vehicle commands or separate QA were used. [Apple launchd documentation](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/CreatingLaunchdJobs.html).
