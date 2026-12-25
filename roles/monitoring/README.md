# Monitoring

Collectors are opt-in. Set `monitoring_package_audit_enabled: true` to install
the FreeBSD pkg collector and its cron entries. Leaving it false skips setup
and leaves existing files alone. The role does not manage Node Exporter.

Requires pkg, sudo, Python 3 and a Node Exporter textfile directory writable
by nobody. Set `monitoring_textfile_dir` (default /var/tmp/node_exporter)
and `monitoring_package_audit_python` (default /usr/local/bin/python3).
The prefix `monitoring_package_audit_prefix` defaults to freebsd and identifies
the script, cron file, working directory, output file and metric names.
Keep it stable to avoid leaving old jobs behind.

The daily job refreshes package metadata and VuXML at 06:24 local time.
The cached job rechecks every five minutes without advancing the daily
success timestamp. Override the five-field schedules with
`monitoring_package_audit_refresh` and `monitoring_package_audit_cached`.
Counts cover unlocked vulnerable packages with a planned upgrade clear of
known findings. Check mode previews files without running the collector.
