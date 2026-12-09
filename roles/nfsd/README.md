# nfsd

Enables the FreeBSD NFS server and supporting services, configures server
flags, and manages `/etc/exports`.

Set `nfsd_exports` to the export entries written to `/etc/exports`, and
`nfsd_flags` to the server arguments. Changes restart the NFS services.
