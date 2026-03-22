$timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
$logFile = "C:\Users\prate\OneDrive\Desktop\multi_cloud_data_pipeline\logs\scheduler_log.txt"

"[$timestamp] Pipeline started..." | Out-File -Append -FilePath $logFile

& "C:\Users\prate\anaconda3\envs\fakenews-dl\python.exe" "C:\Users\prate\OneDrive\Desktop\multi_cloud_data_pipeline\scripts\pipeline.py"

$timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
"[$timestamp] Pipeline finished!" | Out-File -Append -FilePath $logFile
