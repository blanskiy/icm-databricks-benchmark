# Runs icm2ontology against the dev workspace with the settings from .env.local.
# Usage: .\results\ontology\run.ps1 plan|apply|drift <name> [extra args]
param([string]$cmd, [string]$name)
$root = Resolve-Path "$PSScriptRoot\..\.."
Set-Location $root
$env:ICM_WAREHOUSE_ID = ((Get-Content .env.local | Where-Object { $_ -match '^ICM_WAREHOUSE_ID=' }) -split '=', 2)[1].Trim()
& .\.venv\Scripts\python.exe toolkit/icm2ontology/icm2ontology.py $cmd toolkit/icm2ontology/example/ontology `
    --target icm_bench.dev_blanskiy_bench --prefix dev_ --json "results/ontology/$name.json" @args 2>&1 |
    Tee-Object "results/ontology/$name.txt"
"exit code: $LASTEXITCODE" | Tee-Object -Append "results/ontology/$name.txt"
