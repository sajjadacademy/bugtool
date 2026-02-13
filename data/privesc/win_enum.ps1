# EPTool Windows Enum Stub
Write-Host "--- System Info ---"
systeminfo
Write-Host "--- User Privs ---"
whoami /priv
Write-Host "--- Services ---"
Get-Service | Where-Object {$_.Status -eq "Running"}
Write-Host "--- Unquoted Paths ---"
wmic service get name,displayname,pathname,startmode | findstr /i "Auto" | findstr /i /v "C:\Windows\\" | findstr /i /v """
