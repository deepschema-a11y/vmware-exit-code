# cores.ps1
Get-VMHost | Select-Object Name,
  @{n='Sockets';e={$_.ExtensionData.Hardware.CpuInfo.NumCpuPackages}},
  @{n='Cores';e={$_.ExtensionData.Hardware.CpuInfo.NumCpuCores}} |
  Export-Csv -NoTypeInformation cores.csv
