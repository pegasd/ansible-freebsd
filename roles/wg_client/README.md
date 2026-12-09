# wg_client

Installs WireGuard tools, writes a root-only client configuration, and enables
the interface at boot.

Set `wg_client_interface_address` and `wg_client_network` with the client
address and VPN network.

Set `wg_client_interface_private_key`, `wg_client_peer_public_key`, and
`wg_client_peer_endpoint` for the tunnel. Keep the private key in Ansible
Vault or another secret store. The generated configuration is mode `0600`.
Changes notify a WireGuard restart.
