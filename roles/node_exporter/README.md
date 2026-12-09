# node_exporter

Installs Node Exporter and enables its rc service.

Set `node_exporter_devstat_enabled: true` to enable FreeBSD disk I/O
metrics. Set it to `false` to remove that collector flag. The role leaves
existing arguments alone when the setting is omitted.

The package defaults control its listen address and other collectors. Changes
to the devstat setting notify a service restart.
