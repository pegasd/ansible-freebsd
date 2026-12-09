# glances

Installs Glances and configures its web service through an rc script.

Set `glances_python_version` to the package's Python version. Set
`glances_command_interpreter` when adopting an rc script that uses a
different interpreter path. The default interpreter follows
`glances_python_version`.
Set `glances_install_bottle: false` for installations that do not use the
FreeBSD Bottle package.

Set `glances_command_arguments` to pass arguments to the service. The role
enables the web server without adding authentication. Restrict access through
the network or a protected reverse proxy.
