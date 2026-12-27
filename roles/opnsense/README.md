# opnsense

Manages selected OPNsense resources using the `oxlorg.opnsense` API collection.
Run the role on the Ansible controller with `hosts: localhost`,
`connection: local` and `become: false`. Install `httpx[http2]` in the
Python environment that runs the modules.

The consuming play must set `opnsense_api_host`, `opnsense_api_key`, and
`opnsense_api_secret`, and provide `module_defaults` for
`group/oxlorg.opnsense.all` with those credentials and `ssl_verify: true`.
Use Ansible Vault or an external secret store for credentials. Supply
`ssl_ca_file` when the firewall uses a private CA.

The role currently manages WireGuard general state, local server instances,
and peers. Defaults are an enabled service and empty server and peer lists.
Server entries require `name` and `allowed_ips`. Peer entries require `name`,
`allowed_ips`, and `public_key`. See the O-X-L WireGuard module documentation
for optional fields supported by the installed version.

Server and peer tasks suppress output because their arguments can include
private keys and pre-shared keys. Keep those values encrypted. The role does
not remove entries omitted from its lists. WireGuard reloads after each
managed server or peer by default. Set `opnsense_wireguard_reload: false` to
stage a batch for a separate reload.

Check mode queries the firewall API and reports pending changes without
applying them. It requires a reachable firewall and valid credentials.

Review OPNsense version compatibility before upgrades.
Native firewall rules, legacy ISC DHCP, interface addressing/assignments,
system users and SSH, AdGuardHome, and other plugin settings are not managed
by this role yet.
