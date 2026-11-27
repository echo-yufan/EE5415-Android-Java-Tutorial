param([string]$JavaHome = $env:JAVA_HOME, [string]$SdkPath = $env:ANDROID_HOME)
$ErrorActionPreference = 'Stop'
if (-not $JavaHome) { throw 'Pass -JavaHome pointing to JDK 11.' }
if (-not $SdkPath) { throw 'Pass -SdkPath pointing to your Android SDK.' }
$env:JAVA_HOME = $JavaHome
$projectRoot = Split-Path $PSScriptRoot -Parent
$projects = Get-ChildItem -LiteralPath (Join-Path $projectRoot 'exam-kit') -Directory | Where-Object { $_.Name -match '^0[0-4]-' } | Sort-Object Name
foreach ($project in $projects) {
    Write-Output ('BUILD: ' + $project.Name)
    # This machine-specific file is ignored by Git and source ZIP packaging.
    ('sdk.dir=' + $SdkPath.Replace('\','/')) | Set-Content -Encoding ascii (Join-Path $project.FullName 'local.properties')
    Push-Location $project.FullName
    try {
        & .\gradlew.bat --offline assembleDebug lintDebug --console=plain
        if ($LASTEXITCODE -ne 0) { throw ('Build failed: ' + $project.Name) }
    } finally { Pop-Location }
}
