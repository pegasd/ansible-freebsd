# web_proxy

Install nginx and certbot, manage vhosts to use `proxy_pass`

Set `web_proxy_certbot_email` when requesting certificates. Set
`web_proxy_worker_processes` and `web_proxy_client_max_body_size` to match
the desired nginx settings.

Set `web_proxy_vhosts` to the virtual hosts and upstreams. Set
`web_proxy_certs` to request certificates with Cloudflare DNS validation.
Certificate requests require `web_proxy_certbot_email` and
`web_proxy_certbot_cloudflare_token`. Store the token in Ansible Vault or
another secret store. The role writes the Cloudflare credentials file with
mode `0600`. Set `web_proxy_certbot_renew_cron_enable` and its schedule
variables to control renewal.

### Limitations
- The role copies `options-ssl-nginx.conf` from the installed
  `certbot-nginx` package path, which may change between package versions.
