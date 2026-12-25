# Gamescores

Run as root on FreeBSD with community.general and /usr/local/bin/python3.
Set `gamescores_source` to a trusted controller-side Python server that
accepts the SQLite filename as its first argument. Set `gamescores_root`
(default /var/db/gamescores) to a dedicated root-controlled path on mounted
storage. The role creates a gamescores account and private data directory,
installs server.py and the rc script, and enables the service. Changes to
either file restart the service. Existing data/scores.sqlite is preserved.

Check mode previews files and boot policy. Ownership checks require the
account to exist. Service checks require an installed rc script.
