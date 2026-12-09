# virt

Installs bhyve and vm-bhyve packages, enables the VMM module and vm-bhyve, and
initializes the configured bridge and storage.

Set `virt_storage_location` to the vm-bhyve storage directory and
`virt_interface` to the bridge name. Optionally set `virt_vms_on_startup`
and `virt_vm_delay`. The role uses the default IPv4 interface as the bridge
uplink and runs `vm init` when the storage config marker is absent.
