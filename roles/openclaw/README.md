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

Set `openclaw_tmp_dir` to an existing private directory for TMPDIR, TMP and
TEMP. OpenClaw can also use its own preferred temporary path. Set
`openclaw_log_file` to redirect daemon output (default `/var/log/openclaw.log`).
Use absolute paths without spaces and a root-controlled log parent.

Optionally map ZFS dataset names to absolute mount points in
`openclaw_required_zfs_mounts`. The rc startup check requires each mapping
to be mounted read-write. Unless using managed temporary storage, provision these filesystems
before applying the role. By default the role requires no ZFS mounts.

Set `openclaw_post_install_tasks` to a trusted tasks file when the consuming
playbook needs version-specific preparation before gateway startup. In check
mode the file runs only if the pinned package is already installed.

## Release-specific patches

The [2026.9.5 audit](patches/2026.9.5/README.md) and
[2026.12.16 compatibility helper](patches/2026.12.16/README.md) document
the exact npm builds and patch procedures. A post-install task file can
locate a helper under `{{ role_path }}/patches/<version>/apply.py`.
Patching is opt-in. Run the plugin helper as the plugin owner.

## Optional provisioning

All three features are off by default. Keep package pins, storage names
and paths in the consuming playbook.

- Set `openclaw_private_node_dir` to a dedicated directory first in
  `openclaw_execution_path`. Provide `openclaw_private_node_pkg_url` (HTTPS),
  `openclaw_private_node_pkg_sha256` and `openclaw_private_node_sha256`.
  Verify the package against the signed FreeBSD catalog before pinning it.
  The role extracts only the executable. Shared libraries must already be
  installed. The role tests the executable before publishing and before npm.
  Use the `openclaw_runtime` tag to maintain just the private runtime.
- Set `openclaw_manage_storage: true` to manage a private temporary ZFS
  dataset and a dedicated log directory. Specify `openclaw_tmp_dataset`,
  `openclaw_tmp_dir`, `openclaw_log_file` and `openclaw_required_zfs_mounts`
  including the temporary mapping and all backing mounts. The log parent
  must be exclusively for OpenClaw. Only the temporary dataset can be
  created. Existing contents must be archived and moved first.
  The `openclaw_storage` tag includes account creation and storage checks.
- Set `openclaw_freebsd_patches: true` for the supported 2026.12.16 release
  instead of a custom post-install hook. Requires Python 3 and the standard
  /usr/local global npm prefix. For Codex set `openclaw_codex_plugin_spec`
  to the exact matching @openclaw/codex release and set
  `openclaw_codex_plugin_integrity` to its npm integrity value.
  The role uses passwordless sudo as the service account to inspect the
  plugin when enabled. Stop the gateway before applying patches. Only set
  `openclaw_codex_reconcile: true` during maintenance with the gateway
  stopped to install a missing or mismatched plugin. Leave the gateway
  disabled during maintenance to prevent automatic startup.

Check mode verifies existing binaries, mounts and package records. It
reports a pending private runtime installation without downloading it.
It skips patch checks when npm would change the gateway. It never installs
the plugin or starts the service. Missing prerequisites can prevent a
complete check on a new host.
