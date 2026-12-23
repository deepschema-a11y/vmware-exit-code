# hv-config-export.ps1
$dir = "D:\export\$(Get-Date -Format yyyy-MM-dd)"
New-Item -ItemType Directory -Path $dir -Force | Out-Null
Get-VMSwitch | Export-Clixml "$dir\switches.xml"
Get-ClusterGroup | Export-Clixml "$dir\groups.xml"
Get-VM -ComputerName (Get-ClusterNode).Name | Select-Object Name, ComputerName |
  Export-Csv "$dir\placement.csv" -NoTypeInformation
