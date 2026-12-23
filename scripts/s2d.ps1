# s2d.ps1
Enable-ClusterStorageSpacesDirect
New-Volume -FriendlyName vol1 -FileSystem CSVFS_ReFS `
  -StoragePoolFriendlyName S2D* -Size 4TB
Get-StorageJob
