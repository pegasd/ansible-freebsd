# ansible-freebsd

Ansible collection `pegasd.freebsd` for configuring FreeBSD servers. Run the
roles against the target FreeBSD host with facts gathered and privilege
escalation where the managed files and services require it. Keep host-specific
versions, paths, IDs and secrets in the consuming playbook.

The [`opnsense`](roles/opnsense/) role is an exception: it runs on the
controller and manages selected OPNsense resources through the firewall API.

- [`crash_dumps`](roles/crash_dumps/) configures compressed panic dumps and ZFS storage for savecore.
- [`gamescores`](roles/gamescores/) can manage a Python scoreboard service with a private SQLite directory.
- [`monitoring`](roles/monitoring/) can publish optional package vulnerability metrics for Node Exporter.
- [`opnsense`](roles/opnsense/) manages WireGuard service, server and peer
  configuration through the OPNsense API.
- `base` configures packages and Sendmail boot services. `users` manages users
  and their dotfiles.
- [`web`](roles/web/README.md) serves a static site with nginx.
- `web_proxy` installs nginx and Certbot and configures reverse proxy
  virtual hosts. `unbound` and `wireguard` configure DNS and WireGuard
  services.
- [`sshd_key_only`](roles/sshd_key_only/) restricts SSH logins to non-root users with public keys.
- `pf` installs a validated PF ruleset and enables the FreeBSD PF service.
- `unbound_local` configures the FreeBSD base resolver, search domains
  and private DNSSEC exceptions.
- [`furumusic`](roles/furumusic/README.md) provisions a FreeBSD jail, installs
  runtime packages and manages the player’s rc service. The optional application entry point also manages source builds and PostgreSQL.
- `homepage` adopts an existing Homepage jail definition and rc service.
  Supply the jail parent directory, interface and current application settings.
  The role requires existing deployment files and leaves jail boot policy,
  application builds, mounts, dashboard files and secrets to separate
  management.
- `grafana`, `prometheus` and `node_exporter` configure monitoring
  services. `snoopy` checks configured rc services.
- `gitea`, `vaultwarden`, `plex`, `jellyfin` and `media` configure
  application and media services.
- [`openclaw`](roles/openclaw/) adopts an npm-installed OpenClaw gateway. Set its version and
  host-specific paths and IDs in the playbook, and provision its configuration
  and credentials separately.
- `virt`, `nfsd`, `wg_client` and the other service roles support
  virtualization, file sharing, and host integrations. Consult each role's
  README for its variables and prerequisites.

For local development, expose the checkout as
`ansible_collections/pegasd/freebsd` under a directory listed in
`ANSIBLE_COLLECTIONS_PATH`. Existing hosts can be reviewed with
`ansible-playbook --check --diff`. Check mode previews supported changes
without applying them. Review each role's README for tasks that check mode
skips, required existing files and service behavior.
