# Crash dumps

Run as root on FreeBSD with community.general, a mounted ZFS pool and an
existing dump-capable device. Set both required inputs explicitly.
`crash_dumps_device` is the absolute /dev path of the intended panic target.
`crash_dumps_dataset` names a dedicated child dataset for saved dumps.
Neither has a default. Verify the device before applying the role.

The kernel writes compressed dumps to the device. At boot savecore copies
them to /var/crash. The role refuses to cover existing files, restricts the
mount to root, reserves 2048 KiB and restarts dumpon only on settings changes.
Check mode inspects the mounted dataset and active device without restarting
dumpon. A device mismatch fails verification even in check mode. Directory
permissions and minfree are checked only after the dataset exists.
