# dc-health.ps1
repadmin /replsummary
dcdiag /q
netdom query fsmo
Get-ADDomainController -Filter * | Select-Object Name, Site, OperatingSystem
