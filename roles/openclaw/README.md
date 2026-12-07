# OpenClaw

Adopts an npm-installed OpenClaw gateway on FreeBSD. Set `openclaw_version`
to the release to install. The role manages the runtime packages, service
account and directories, rc script, and boot policy.

On an existing host, set `openclaw_root`, `openclaw_uid`, and
`openclaw_gid` to match the deployment. Ensure any backing dataset is
mounted before applying the role.

Restore or provision `openclaw.json` in `openclaw_state_dir` and provision
its credentials separately before setting `openclaw_enabled: true`. The
role manages directory metadata and leaves their contents untouched.
It starts a configured gateway if needed. Applying a change to an already
running gateway leaves the process running until its next restart.

The role covers the gateway. Manage optional agent binaries and their
authentication separately.
