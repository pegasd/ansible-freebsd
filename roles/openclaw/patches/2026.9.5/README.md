# OpenClaw 2026.9.5 patch audit

These four optional edits are based on the canonical npm package. `patches.json` records the tarball integrity and
the expected file hashes. The gateway role does not apply the edits.

| Patch | Purpose |
| --- | --- |
| `freebsd-negative-device-id` | Accept signed device IDs on FreeBSD. The inode check remains unsigned. |
| `freebsd-process-start` | Use the `ps` path for FreeBSD process start times. Review compatibility with existing locks and leases before enabling. |
| `codex-discovery-version` | Change the model-catalog HTTP query from client version `0.154.0` to `0.156.0`. Keep pending a catalog comparison. |
| `codex-model-fallback` | Include GPT-6 Sol, GPT-6 Luna, GPT-6.1 Sol and GPT-6.3 Astra in the GPT-5.6 template fallback. Review against the account's live catalog and runtime model route. |

Verify the registry tarball against the integrity in the manifest, then
extract it into a staging directory. From this directory, check the device-ID
patch with `python3 apply.py /path/to/staging/package freebsd-negative-device-id`.
Add `--apply` to write the selected patches to that staging tree. Select both
worker patches in one invocation to apply both edits to the same bundle.
Each run expects pristine source files and verifies every selected output before
writing. The npm lifecycle marker, backup bundle, and rc wrapper are outside
the patch series.

## Discovery follow-up

To isolate the discovery edit in staging, compare `0.154.0` and `0.156.0`
with the same account, runtime, CLI, allowlist, and other patches. Use fresh
catalog caches in both cases. Record the model's visibility in each catalog,
the resolved runtime, and whether a turn completes.
