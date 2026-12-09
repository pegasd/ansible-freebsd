# snoopy

Snoopy is a good boy (;

He's an extremely simple watchdog for any FreeBSD service.

Set `snoopy_services` to the FreeBSD rc service names to check every minute
in root's crontab. The list defaults to empty. Ansible adopts an existing
unmarked entry when its schedule and command match exactly.

The role installs the watchdog script at `/usr/local/bin/snoopy`. Checks run
as root.
