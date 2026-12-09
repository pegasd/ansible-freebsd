# gitea

Installs Gitea, enables its rc service, and writes settings to
`/usr/local/etc/gitea/conf/app.ini`. Changes notify a service restart.

Set `gitea_disable_config_check: true` only for deployments that need the
FreeBSD startup configuration check disabled.

Set `gitea_settings` to a list of `name` and `value` entries. Values are
written to the Gitea configuration file, so keep credentials in the consuming
playbook's secret store.
