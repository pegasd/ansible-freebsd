# pegasd.freebsd.pf

Manage the PF ruleset and enable the FreeBSD base system PF service. The
role requires root privileges and the `community.general` collection.

| Variable | Default | Description |
| --- | --- | --- |
| `pf_rules_content` | Required | Complete PF ruleset as a string. |
| `pf_rules_path` | `/etc/pf.conf` | Absolute destination path. The role also sets `pf_rules` in `rc.conf`. |

The role validates a changed ruleset with `pfctl -nf` before installing it.
It reloads PF when the ruleset file or its configured path changes. Check mode
reports pending changes and skips module loading, PF syntax validation and reload.

For a host that should pass traffic on every interface, including loopback,
use the built-in FreeBSD interface group `all`:

```yaml
roles:
  - role: pegasd.freebsd.pf
    vars:
      pf_rules_path: /etc/pf-passthrough.conf
      pf_rules_content: |
        set skip on "all"
```
