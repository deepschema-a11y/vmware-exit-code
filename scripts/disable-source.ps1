# disable-source.ps1
param($Name)
$vm = Get-VM -Name $Name
if ($vm.PowerState -ne 'PoweredOff') { throw "$Name is still running" }
Get-NetworkAdapter -VM $vm | Set-NetworkAdapter -StartConnected:$false -Confirm:$false
Set-VM -VM $vm -Name "$Name-MIGRATED" -Confirm:$false
