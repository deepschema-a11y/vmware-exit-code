# hv-status.ps1
Get-ClusterNode | Select-Object Name, State
Get-ClusterSharedVolume | Select-Object Name, State
Get-VM -ComputerName (Get-ClusterNode).Name | Group-Object State
