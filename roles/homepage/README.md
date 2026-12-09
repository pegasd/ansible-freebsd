# Homepage

Adopts the jail definition, rc script, and Homepage-specific rc settings for an
existing FreeBSD jail named `homepage`. Run the role on the FreeBSD jail host
with privilege escalation.

| Variable | Default | Purpose |
| --- | --- | --- |
| `homepage_jail_parent` | Required | Absolute path to the directory containing the `homepage` jail root. |
| `homepage_jail_interface` | Required | Host interface in the existing jail definition. |
| `homepage_enabled` | Required | Boolean controlling Homepage startup inside the jail. |
| `homepage_app_dir` | `/usr/local/www/homepage` | Default application directory inside the jail. |
| `homepage_port` | `8080` | HTTP port inside the jail. |

Supply the current host values and review a check-mode run with `--diff` before
applying the role. The role requires the existing jail definition at
`/etc/jail.conf.d/homepage.conf` and the existing rc files inside the jail. It
models a jail with inherited IPv4 networking and expects the host's jail boot
configuration to be managed separately. Application builds, dashboard
configuration, secrets, mounts, and process lifecycle are managed separately.
