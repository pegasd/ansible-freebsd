# web

Installs nginx on FreeBSD, enables its rc service, and serves one static website.
Use this role on a dedicated nginx instance because it owns the main
`/usr/local/etc/nginx/nginx.conf` file. Do not combine with `web_proxy` on the same host.

| Variable | Default | Purpose |
| --- | --- | --- |
| `web_listen_address` | `127.0.0.1` | IPv4 address to bind. The address must be available when nginx starts. |
| `web_listen_port` | `8080` | HTTP port. Terminate TLS at a trusted proxy when serving remote clients. |
| `web_api_port` | `0` | Proxy /api/ to this loopback HTTP port when nonzero. |
| `web_allowed_clients` | `[127.0.0.1]` | Allowed client addresses or CIDRs. When behind a proxy, allow the proxy's upstream source address. |
| `web_document_root` | `/usr/local/www/static-site` | Root-owned static asset directory. Use an absolute path without spaces. |
| `web_index_src` | `index.html` | Controller-side source for the landing page. Set to an empty string to manage the page separately. |

Run with privilege escalation and the `community.general` collection. Additional
static assets can be deployed separately beneath the document root. Directory
listing, symlinks, and dotfiles are disabled. The content security policy permits
same-origin scripts and styles in separate files.

Check mode predicts package, directory, and configuration changes. On a fresh
host it skips child paths and service checks that require the package or document
root to exist. Live runs validate the nginx configuration before replacing it.
