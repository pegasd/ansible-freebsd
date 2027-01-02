# Buddy

Install Buddy Server on FreeBSD with a signed pkg repository, a dedicated
service account and an optional game adapter. The default listener uses
loopback. Set up a private TLS proxy before accessing it from other devices.
The viewer uses HTTP Basic authentication and must stay on a trusted network.

## Example

Run with facts and privilege escalation. Install the `community.general`
collection on the controller. Supply a matching public key and its SHA-256
digest from a trusted source.

```yaml
- hosts: game_servers
  become: true
  roles:
    - role: pegasd.freebsd.buddy
      buddy_repository_url: '{{ signed_repository_url }}'
      buddy_public_key_src: '{{ playbook_dir }}/files/buddy.pub'
      buddy_public_key_sha256: '{{ trusted_key_digest }}'
      buddy_plugins: [ ravenswatch ]
```

For offline installs, replace `buddy_repository_url` with
`buddy_repository_src`, the absolute path to a signed repository directory
on the controller. Include its catalog and `All/` packages. Keep signing keys
outside this directory. The role installs missing packages from the Buddy
repository. It leaves package upgrades and removal to the operator.

## Settings

| Variable | Default | Purpose |
| --- | --- | --- |
| `buddy_archive` | `/var/db/buddy` | Private directory for the service identity, credentials and recordings |
| `buddy_dataset` | empty | Optional ZFS dataset mounted at the archive |
| `buddy_bind` | `127.0.0.1` | Loopback or private IPv4 address |
| `buddy_port` | `8090` | Unprivileged HTTP port |
| `buddy_plugins` | `[]` | Zero or one game adapter, installed as `buddy-server-<name>` |
| `buddy_repository_url` | empty | HTTPS pkg repository for the target ABI |
| `buddy_repository_src` | empty | Local alternative to the HTTPS repository |
| `buddy_public_key_src` | empty | Absolute path to the verification key on the controller |
| `buddy_public_key_sha256` | empty | Required lowercase SHA-256 digest of the key file |

Use the split packages that provide the `buddy` rc service and service
account. When enabling ZFS, supply a new mount point or an existing writable
dataset already mounted there. The role disables execution, device files and
setuid on this dataset. Back up the entire archive privately.

For a directory without ZFS management, use a new path or an existing
directory owned by the service account. In check mode the role validates
the key and storage, skips catalog updates and the HTTP probe, and skips
package checks if the repository has pending changes. Service configuration
requires an installed rc script. A live run checks for an HTTP 401 response.

## Pairing

Run these commands interactively on the server as an administrator, adjusting
the archive path for your installation. Keep the password and pairing code
out of playbooks and logs.

```sh
sudo -u buddy env BUDDY_ARCHIVE=/var/db/buddy /usr/local/bin/buddy-server password
sudo -u buddy env BUDDY_ARCHIVE=/var/db/buddy /usr/local/bin/buddy-server pair
```

Use the username `buddy` in the viewer. Enter the one-time code under
Social → Devices → Add device, then confirm the expected device at the
server prompt. The role never performs pairing.
