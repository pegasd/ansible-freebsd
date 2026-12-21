# OpenClaw 2026.12.16 FreeBSD patches

These optional edits target the published npm builds of `openclaw` and
`@openclaw/codex` at 2026.12.16. The gateway role applies them only when
the consuming playbook explicitly includes patch tasks.

| Target | Purpose |
| --- | --- |
| SQLite file identities | Encode signed 64-bit FreeBSD device and inode values as unsigned decimal strings. |
| Doctor repair admission | Use the same representation when comparing the registered identity with a fresh stat. |
| Gateway process inspection | Pass separate FreeBSD ps output selectors for process and command lookups. |
| Codex stdio transport | Use separate ps selectors for process discovery and filtered PID queries. |

The helper embeds the file manifest so Ansible can transfer a single script.
It verifies package name and version, regular files, known SHA-256 digests,
and expected transformations before writing. Some generated bundles need
several edits in sequence. Known intermediate and final hashes allow safe
retries. Unknown content fails validation.

Verify the published artifacts before staging them. The npm integrity values are

- `openclaw` — `sha512-mhLE3PUWgGa3Uemsh3ZMEGFV382XaVJAp+ithRkh4kGlp7Rc8fkNzsQ3JOP7PquJGr8n/bcGkNoicWlB/mnQXw==`
- `@openclaw/codex` — `sha512-FsDTgzx27FBT/eH6ulFPS1uX9cF5f42uj5HJxabfyNnS1HSobo/waeP9Raj2o7Xwy1TFsWT7n39AoQSdeKwziw==`

Run each check as the owner of the corresponding package. Pass the plugin
root reported by the verified installation record.

```sh
python3 apply.py /path/to/openclaw --check
python3 apply.py /path/to/codex --codex-plugin --check
```

With the gateway stopped, use `--apply` to write the changes. Repeat both
checks and expect `changes=0`. Recheck after a package or plugin refresh.
These userspace fixes cover SQLite and process compatibility. They provide
no protection against kernel or filesystem faults.
