# safe-to-drain.ps1
$jobs = Get-StorageJob | Where-Object JobState -ne 'Completed'
$bad = Get-VirtualDisk | Where-Object HealthStatus -ne 'Healthy'
if ($jobs -or $bad) { 'wait' } else { 'safe' }
