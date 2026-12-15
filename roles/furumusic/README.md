# Furumusic

Run on a FreeBSD jail host with privilege escalation, Python, pkg and
`community.general`. The role bootstraps the `furumusic` jail from a verified
base archive, mounts a dedicated writable library, installs packages and
enables the player at jail startup. It shares the host IPv4 network and
uses separate System V IPC namespaces.

| Input | Purpose |
| --- | --- |
| `furumusic_jail_parent` | Parent of the jail root, which defaults to `<parent>/furumusic` |
| `furumusic_base_url`, `furumusic_base_sha256` | HTTPS URL and release manifest checksum of a compatible FreeBSD base archive |
| `furumusic_base_cache` | Existing download directory, default `/var/cache` |
| `furumusic_dns` | IPv4 address of the resolver |
| `furumusic_library` | Dedicated host directory ending in `/library`. The role manages ownership and mounts it at `/library` |
| `furumusic_uid` | Numeric UID and GID reserved for the jailed service account |
| `furumusic_packages` | Packages available to the jail. Defaults to `furumusic`, `ca_root_nss`, `onnxruntime`, `ffmpeg` and `chromaprint` |
| `furumusic_bind`, `furumusic_port` | Listen address and port, default `127.0.0.1` and `8000` |

Supply a package repository containing the player or override the package
list and provide `/usr/local/bin/furumusic` separately. The rc script expects
a local PostgreSQL database and login named `furumusic` with peer authentication
on the `/tmp` socket. Keep setup on loopback until an administrator exists.

The default entry point runs `provision` followed by `rc`. Import them
separately to prepare the database or supply the binary in between.
The consuming playbook controls database initialization and player restarts.

Check mode previews bootstrap on a new host. On a running jail it also checks
the jail definition, packages and rc configuration. Numeric IDs that exist
only in the jail can cause host account lookup warnings in check mode.
