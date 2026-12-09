# vaultwarden

Installs Vaultwarden, creates its service account, enables the rc service, and
sets its data directory with `vaultwarden_directory`. The default path is
`/usr/local/www/vaultwarden`. Directory contents and application secrets must
be provisioned separately. The role creates the service account and configures
the service to use it. Changes notify a service restart.
