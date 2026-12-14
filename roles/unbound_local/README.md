# unbound_local

Enable and start the FreeBSD base system's `local_unbound` resolver. Run as
root with `community.general` installed and working upstream DNS configured.
Use the standard FreeBSD paths and leave loopback port 53 available.

On first start the rc script runs `local-unbound-setup` if the main config
is missing. It points the host at loopback and configures `resolvconf` to
update `/var/unbound/forward.conf` from interface DNS settings. Existing
installations must already use this integration and include
`/var/unbound/conf.d/*.conf`. The role leaves generated files and DHCP
settings in place and manages only the search line in `/etc/resolv.conf`.

- `unbound_local_search_domains` defaults to `[]`, preserving the current
  search list. Supply an ordered list to set it.
- `unbound_local_insecure_domains` defaults to `{}`. Map a domain without
  its trailing dot to `true` to disable DNSSEC validation for that subtree.
  Set it to `false` to remove its `conf.d/<domain>.conf` file. Omitted
  domains are unmanaged. These exceptions do not configure forwarders.
- `unbound_local_allow_localhost_queries` defaults to `false`. Set it to
  `true` to allow Unbound to query a local upstream with
  `do-not-query-localhost: no`. Returning to `false` removes the override.

Changes to snippets notify a single reload. FreeBSD checks the configuration
before reloading. Use `--check --diff` to preview changes. Check mode cannot
perform first-start setup or validate a proposed configuration by reloading.
