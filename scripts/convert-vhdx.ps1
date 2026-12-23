# convert-vhdx.ps1
param($Source, $Dest)
& qemu-img.exe convert -p -f vmdk -O vhdx -o subformat=dynamic $Source $Dest
Get-VHD -Path $Dest | Select-Object VhdFormat, Size, FileSize
