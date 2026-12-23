# bitlocker-suspend.ps1
Get-BitLockerVolume | Select-Object MountPoint, ProtectionStatus
Suspend-BitLocker -MountPoint 'C:' -RebootCount 0
# confirm recovery key is stored before moving
