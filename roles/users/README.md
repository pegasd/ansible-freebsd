# users

Simple users management.

Set `users_groups` to the supplementary groups to append to managed users.
Set `users_home_base` if dotfile checkouts and sync destinations belong
outside `/home`.

Define `users` as a mapping of account names to `name`, `gh_keys`, and
`gh_dotfiles`. The role adds those GitHub keys, clones dotfiles once, and
syncs them into each home directory. Define `users_static` for system users
with a numeric `uid` and no home directory. Set `users_storage_group` to
append a shared storage group to managed users.
