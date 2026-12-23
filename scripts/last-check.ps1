# last-check.ps1
Get-VMHost | ForEach-Object {
  [pscustomobject]@{ Host = $_.Name; VMs = @(Get-VM -Location $_).Count
                     State = $_.ConnectionState }
}
Get-Datastore | Select-Object Name, CapacityGB, FreeSpaceGB
