# inventory.ps1
Get-VM | ForEach-Object {
  [pscustomobject]@{
    Name      = $_.Name
    Power     = $_.PowerState
    CPU       = $_.NumCpu
    MemGB     = $_.MemoryGB
    UsedGB    = [math]::Round($_.UsedSpaceGB, 1)
    GuestOS   = $_.Guest.OSFullName
    Firmware  = $_.ExtensionData.Config.Firmware
    Snapshots = @(Get-Snapshot -VM $_).Count
    Networks  = (Get-NetworkAdapter -VM $_).NetworkName -join ';'
  }
} | Export-Csv -NoTypeInformation inventory.csv
