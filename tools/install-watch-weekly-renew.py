#!/usr/bin/env python3
"""Install WatchBridge's daily Mac renewal (or optional connection/weekly checks)."""
import argparse
import datetime as dt
import fcntl
import json
import os
from pathlib import Path
import plistlib
import shutil
import subprocess

LABEL = 'dev.foldbridge.weekly-renew'
DEFAULT = Path.home() / 'Library/Application Support/FoldBridge/AutoRenew/config.json'


def command(*args):
    return subprocess.run(args, check=True, capture_output=True, text=True)


def save_json(path, value):
    temporary = path.with_suffix('.tmp')
    temporary.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')
    temporary.chmod(0o600)
    temporary.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', type=Path, default=DEFAULT)
    parser.add_argument('--mode', choices=['daily','connected','weekly'], default='daily',
                        help='Daily renewal (default), regular connection checks, or legacy weekly schedule')
    parser.add_argument('--check-interval', type=int, default=60, help='Seconds between connection checks (minimum 30)')
    parser.add_argument('--minimum-renew-hours', type=int, default=24,
                        help='Minimum time between successful renewals unless expiry is within 24 hours')
    parser.add_argument('--weekday', type=int, choices=range(1, 8), default=5,
                        help='Local weekday: Monday=1 ... Sunday=7 (default Friday)')
    parser.add_argument('--hour', type=int, choices=range(24),
                        help='Local hour (default 14 for daily; 16 for weekly)')
    parser.add_argument('--minute', type=int, choices=range(60), default=0)
    parser.add_argument('--remove', action='store_true', help='Remove only this renewal schedule')
    args = parser.parse_args()
    if args.hour is None: args.hour = 14 if args.mode == 'daily' else 16
    if args.check_interval < 30: parser.error('--check-interval must be at least 30 seconds')
    if not 1 <= args.minimum_renew_hours <= 168: parser.error('--minimum-renew-hours must be 1..168')
    config_path = args.config.expanduser().resolve()
    config = json.loads(config_path.read_text())
    folder = Path(config['state_dir']).expanduser().resolve()
    folder.mkdir(parents=True, exist_ok=True)
    folder.chmod(0o700)
    launch_domain = 'gui/' + str(os.getuid())
    job = launch_domain + '/' + LABEL
    agent = Path.home() / 'Library/LaunchAgents' / (LABEL + '.plist')

    if args.remove:
        subprocess.run(['/bin/launchctl', 'bootout', job], capture_output=True)
        agent.unlink(missing_ok=True)
        if config.get('scheduler', {}).get('label') == LABEL:
            config['scheduler']['enabled'] = False
            save_json(config_path, config)
        print(json.dumps({'status': 'renewal_schedule_removed', 'registration_preserved': True}))
        return

    # Never unload a job while it is moving profiles, building or installing.
    installation_lock = (folder / 'run.lock').open('a')
    try:
        fcntl.flock(installation_lock,fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        parser.exit(1,'Renewal is currently running. Retry schedule installation after it finishes.\n')

    source_repo = Path(__file__).resolve().parent.parent
    revision = command('/usr/bin/git', '-C', str(source_repo), 'rev-parse', 'HEAD').stdout.strip()
    snapshot = folder / 'source.git'
    if not snapshot.exists():
        # No hardlinks/alternates: background runs need not access the Documents folder.
        command('/usr/bin/git', 'clone', '--bare', '--no-hardlinks', '--', str(source_repo), str(snapshot))
    command('/usr/bin/git', '-C', str(snapshot), 'fetch', '--no-tags', str(source_repo),
            '+HEAD:refs/heads/weekly-renew-source')
    command('/usr/bin/git', '-C', str(snapshot), 'symbolic-ref', 'HEAD', 'refs/heads/weekly-renew-source')
    runner = folder / 'watch-auto-renew.py'
    shutil.copy2(source_repo / 'tools/watch-auto-renew.py', runner)
    runner.chmod(0o700)

    backup = folder / ('config-before-weekly-' + dt.datetime.now().strftime('%Y%m%dT%H%M%S') + '.json')
    shutil.copy2(config_path, backup)
    backup.chmod(0o600)
    config['repo'] = str(snapshot)
    # Retain the seven-day refresh window. Connected mode refreshes at most
    # daily rather than rebuilding on each one-minute availability check.
    config['renew_before_hours'] = 168
    config['minimum_renew_interval_hours'] = args.minimum_renew_hours if args.mode == 'connected' else 0
    config['scheduler'] = {'kind': 'launchd', 'label': LABEL, 'enabled': True,
                           'mode': args.mode,
                           'source_repo': str(source_repo), 'source_revision': revision}
    if args.mode == 'connected':
        config['scheduler']['check_interval_seconds'] = args.check_interval
    elif args.mode == 'daily':
        config['scheduler'].update(interval_days=1,hour=args.hour,minute=args.minute)
    else:
        config['scheduler'].update(interval_days=7,weekday=args.weekday,hour=args.hour,minute=args.minute)
    save_json(config_path, config)

    agent.parent.mkdir(parents=True, exist_ok=True)
    if agent.exists():
        shutil.copy2(agent, folder / 'weekly-agent-before-install.plist')
    plist = {
        'Label': LABEL,
        'ProgramArguments': ['/usr/bin/python3', str(runner),
                             '--config', str(config_path)],
        'LimitLoadToSessionType': 'Aqua',
        'EnvironmentVariables': {'PYTHONUNBUFFERED': '1', 'PATH': '/usr/bin:/bin:/usr/sbin:/sbin'},
        'StandardOutPath': str(folder / 'weekly.stdout.log'),
        'StandardErrorPath': str(folder / 'weekly.stderr.log'),
    }
    if args.mode == 'connected':
        plist.update(StartInterval=args.check_interval,RunAtLoad=True)
    elif args.mode == 'daily':
        plist['StartCalendarInterval'] = {'Hour':args.hour,'Minute':args.minute}
    else:
        plist['StartCalendarInterval'] = {'Weekday':args.weekday,'Hour':args.hour,'Minute':args.minute}
    # One existing job only: replacing the weekly trigger never duplicates it.
    temporary = agent.with_suffix('.tmp')
    temporary.write_bytes(plistlib.dumps(plist))
    temporary.chmod(0o600)
    temporary.replace(agent)
    subprocess.run(['/bin/launchctl', 'bootout', job], capture_output=True)
    command('/bin/launchctl', 'enable', job)
    command('/bin/launchctl', 'bootstrap', launch_domain, str(agent))
    print(json.dumps({'status': 'renewal_schedule_installed', 'mode': args.mode,
                      'schedule': config['scheduler'], 'agent': str(agent),
                      'renewal_run_now': args.mode == 'connected'}, ensure_ascii=False))


if __name__ == '__main__':
    main()
