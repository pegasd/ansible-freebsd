# Changelog
All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](http://keepachangelog.com/en/1.0.0/)
and this project adheres to [Semantic Versioning](http://semver.org/spec/v2.0.0.html).

## [Unreleased]
### Added
- Add the opnsense role to manage WireGuard services, servers and peers through the firewall API.
- Add the sshd_key_only role for FreeBSD hosts that require public key authentication.
- Add optional source builds, local PostgreSQL setup and readiness checks to Furumusic.
- Add the gamescores role to manage a Python scoreboard service with a private SQLite directory.
- Add the monitoring role to publish optional package vulnerability metrics for Node Exporter.
- Add optional private Node provisioning, ZFS storage management and verified FreeBSD gateway and Codex patching to OpenClaw.
- Add the crash_dumps role for compressed kernel dumps and protected ZFS storage.
- Allow the OpenClaw role to configure temporary storage and daemon logs and require writable ZFS mounts at startup.
- Add optional runtime PATH and post-install tasks to the OpenClaw role, with FreeBSD compatibility patches for 2026.12.16.
- Allow the web role to proxy API requests to a loopback service.
- Allow static sites to manage their own landing page.
- Add the web role for serving private static sites with nginx.
- Add the Furumusic role for jail setup, package installation and rc configuration.
- Initial release.
