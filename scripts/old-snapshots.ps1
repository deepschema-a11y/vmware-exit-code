# old-snapshots.ps1
Get-VM | Get-Snapshot | Where-Object Created -lt (Get-Date).AddDays(-7) |
  Select-Object VM, Name, Created, @{n='SizeGB';e={[math]::Round($_.SizeGB,1)}} |
  Sort-Object SizeGB -Descending
