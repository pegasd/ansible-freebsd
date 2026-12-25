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

## Optional application deployment

Use `ansible.builtin.import_role` with `name: pegasd.freebsd.furumusic` and
`tasks_from: application` to manage the complete jail, player and database.
The default entry point remains unchanged. Use a dedicated fresh jail or
a compatible database with backups. This entry point manages PostgreSQL
socket settings and may restart PostgreSQL and the player.

Provide `furumusic_pg_version` and include the corresponding PostgreSQL
server and contrib packages and runtime dependencies in `furumusic_packages`.
Set `furumusic_remote_bind` to the intended IPv4 listen address. Setup stays
on loopback until an active administrator exists. Tunnel to /admin/setup,
create the account and rerun the play. A live run checks that the player
requires a session and that inbox discovery is registered.

Supply `furumusic_build_profile` (dev or release) and a positive
`furumusic_build_jobs` count. When the binary is missing or
`furumusic_rebuild=true` (default false), set `furumusic_source_dir`
to a trusted local checkout. The build archives the working tree including
uncommitted source changes, compiles inside the jail and skips matching
build stamps. Inspect /var/log/furumusic-build.log inside the jail on failure.

Check mode skips compilation, database changes, restarts and health probes.
With an existing binary it reads administrator status and previews rc changes.
