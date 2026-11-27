param([string]$JavaHome = $env:JAVA_HOME)
$ErrorActionPreference = 'Stop'
if (-not $JavaHome) { throw 'Pass -JavaHome pointing to a JDK (not its bin directory).' }
$projectRoot = Split-Path $PSScriptRoot -Parent
$outputDir = Join-Path $projectRoot 'verification/local/model'
New-Item -ItemType Directory -Path $outputDir -Force | Out-Null
& (Join-Path $JavaHome 'bin/javac.exe') -encoding UTF-8 -d $outputDir (Join-Path $projectRoot 'app/src/main/java/com/example/exam/bmi/BmiCalculator.java') (Join-Path $projectRoot 'tests/BmiCalculatorTest.java')
if ($LASTEXITCODE -ne 0) { throw 'javac failed' }
& (Join-Path $JavaHome 'bin/java.exe') -cp $outputDir BmiCalculatorTest
if ($LASTEXITCODE -ne 0) { throw 'Model checks failed' }
