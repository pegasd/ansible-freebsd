# Key-only SSH

Include `pegasd.freebsd.sshd_key_only` with facts gathered on FreeBSD.
Requires privilege escalation and an existing sshd service.
Test a separate non-root key login and recovery access first.

There are no required variables. The role places a managed block at the top
of /etc/ssh/sshd_config, disables root and password-based login, and requires
public keys. It leaves authorized keys untouched. On changes it backs up the
configuration, validates with sshd -t and reloads the daemon immediately.
Check mode previews the block without a reload or validation of a staged file.
