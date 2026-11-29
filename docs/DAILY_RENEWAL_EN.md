# Daily signing renewal at 2 PM

The owner's final request on 2026-11-29 selects **one run daily at 14:00 in the Mac's local time zone** (Korea on this Mac). Remove minute polling and additional login-time execution. An unreachable or locked Watch waits until the next day's scheduled run.

The minute schedule already skipped device access for 24 hours after successful installation, but attempted connectivity each minute while waiting for renewal. Battery usage was not measured, so negligible impact is not established. The chosen daily schedule reduces repeated work.

On a Mac with renewal configuration:

```sh
python3 tools/install-watch-weekly-renew.py --mode daily --hour 14 --minute 0
```

Defaults are also `daily`, 14:00. Replace the trigger of the existing single LaunchAgent with `StartCalendarInterval` Hour=14, Minute=0. No `StartInterval`, `RunAtLoad` or weekday restriction. macOS may run a missed calendar invocation after waking from sleep; a powered-off Mac cannot execute it. [Apple scheduling documentation](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html).

Actual renewal needs Mac internet, Xcode account access and an unlocked, developer-reachable Watch. Availability checks do not prevent idle sleep; actual processing acquires a temporary assertion. Keep the execution lock that prevents schedule installation from interrupting an active renewal.

The actual November 29 renewal remains complete: **Watch/widget 0.5.33 / build 67**, earliest expiration **December 6, 15:22 KST**. This update only changes scheduling. No additional signing, Watch installation, registration reset or vehicle-setting change. Preserve completion notifications. The previous [minute schedule and renewal record](CONNECTED_RENEWAL_EN.md) remain historical.
