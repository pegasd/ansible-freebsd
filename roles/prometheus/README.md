# prometheus

Installs Prometheus, enables its rc service, and manages
`/usr/local/etc/prometheus.yml`.

Set `prometheus_data_dir` and `prometheus_retention_time` to configure
storage and retention. The scrape and evaluation intervals default to `15s`.
Define `prometheus_scrape_configs` as the scrape jobs used by the template.
Changes notify a service restart.
