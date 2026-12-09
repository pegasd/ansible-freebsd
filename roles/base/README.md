# base

Manages the base package set and optional Sendmail boot policy.

Set `base_packages` and `base_extra_packages` to install packages, and
`base_packages_absent` to remove packages. Set `base_disable_sendmail: true`
to disable the four Sendmail boot services.

The package lists default to empty. Set `base_packages_absent` only for
packages that should be removed from the host.
