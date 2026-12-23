# new-vm.ps1
param($Name, $Vhd, [int]$Gen = 2, [int]$Vlan = 20)
New-VM -Name $Name -Generation $Gen -MemoryStartupBytes 8GB -VHDPath $Vhd -SwitchName vSwitch0
Set-VMProcessor -VMName $Name -Count 4
Set-VMNetworkAdapterVlan -VMName $Name -Access -VlanId $Vlan
Add-ClusterVirtualMachineRole -VMName $Name
