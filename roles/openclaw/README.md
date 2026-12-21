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

Set `openclaw_execution_path` to an absolute, colon-delimited PATH when
OpenClaw needs a separately provisioned Node.js runtime. The npm task and
gateway use the same path. Omitting it preserves the system runtime selection.

Set `openclaw_post_install_tasks` to a trusted tasks file when the consuming
playbook needs version-specific preparation before gateway startup. In check
mode the file runs only if the pinned package is already installed.

## Release-specific patches

The [2026.9.5 audit](patches/2026.9.5/README.md) and
[2026.12.16 compatibility helper](patches/2026.12.16/README.md) document
the exact npm builds and patch procedures. A post-install task file can
locate a helper under `{{ role_path }}/patches/<version>/apply.py`.
Patching is opt-in. Run the plugin helper as the plugin owner.
