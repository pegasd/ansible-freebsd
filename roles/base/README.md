# base

Base role to manage initial FreeBSD system configuration

Set `base_packages` and `base_extra_packages` to install packages, and
`base_packages_absent` to remove packages. Set `base_disable_sendmail: true`
to disable the four Sendmail boot services.
