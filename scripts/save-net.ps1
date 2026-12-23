# save-net.ps1
Get-NetIPConfiguration | ForEach-Object {
  [pscustomobject]@{
    Alias   = $_.InterfaceAlias
    IP      = ($_.IPv4Address.IPAddress) -join ';'
    Gateway = $_.IPv4DefaultGateway.NextHop
    DNS     = ($_.DNSServer.ServerAddresses) -join ';'
  }
} | Export-Csv C:\Windows\Temp\netcfg.csv -NoTypeInformation
