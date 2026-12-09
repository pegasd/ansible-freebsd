# wireguard

Installs WireGuard, writes server and client configurations, and enables the
server interface at boot.

Set `wireguard_address` and `wireguard_network` with the server address and
VPN network. Set `wireguard_port` and `wireguard_interface` as needed, and
define `wireguard_clients` for client configurations.

Keep private keys in Ansible Vault or another secret store. The server config
is mode `0600`; client configs are mode `0640` in a mode `0700` directory.
Changes to the server configuration notify a WireGuard restart.
