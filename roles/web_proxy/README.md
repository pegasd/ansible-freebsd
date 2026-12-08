# web_proxy

Install nginx and certbot, manage vhosts to use `proxy_pass`

Set `web_proxy_certbot_email` when requesting certificates. Set
`web_proxy_worker_processes` and `web_proxy_client_max_body_size` to match
the desired nginx settings.

### Limitations
- Copying `options-ssl-nginx.conf` from `certbot-nginx` feels flaky - source location might change in the future
