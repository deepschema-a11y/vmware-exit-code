# cluster-build.ps1
$nodes = 'HV01','HV02','HV03'
Invoke-Command -ComputerName $nodes {
  Install-WindowsFeature Hyper-V, Failover-Clustering -IncludeManagementTools
}
Restart-Computer -ComputerName $nodes -Wait -For PowerShell -Force
Test-Cluster -Node $nodes
New-Cluster -Name MARLOW-HV -Node $nodes -NoStorage
