# vswitch.ps1
New-VMSwitch -Name vSwitch0 -NetAdapterName 'NIC1','NIC2' `
  -EnableEmbeddedTeaming $true -AllowManagementOS $false
Set-VMNetworkAdapterVlan -VMName app1 -Access -VlanId 20
