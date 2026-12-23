# mirror.ps1
param($Source, $Dest)
robocopy $Source $Dest /MIR /COPYALL /ZB /R:1 /W:1 /XJ /LOG+:C:\logs\mirror.log /NP
