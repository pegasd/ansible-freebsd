# glances

Simple glances configuration

Set `glances_python_version` to the package's Python version. Set
`glances_command_interpreter` when adopting an rc script that uses a
different interpreter path.
Set `glances_install_bottle: false` for installations that do not use the
FreeBSD Bottle package.

Note that this is a very insecure setup. Only use this role if you have some means of securing
your server. Or play around with command args to add username/password protection.
