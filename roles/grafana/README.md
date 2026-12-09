# grafana

Installs Grafana, enables its rc service, and configures its INI settings.

Set `grafana_package` to the FreeBSD package name used by the deployment.
The default is `grafana`.

Set `grafana_settings` to a list of `name` and `value` entries. Changes
notify a Grafana restart.
