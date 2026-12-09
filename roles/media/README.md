# media

Media server environment based around servarr pack

Currently supports:
- lidarr (music)
- radarr (movies)
- sonarr (series)
- readarr (books)
- prowlarr (tracker management)

Set each `media_<service>` variable to enable its service task. Set
`media_user` for the shared service account and each enabled service's
`media_<service>_datadir` to its data directory. Lidarr, Readarr, and Prowlarr
create and assign their data directories. Configure required storage paths and
account ownership before applying the role.
