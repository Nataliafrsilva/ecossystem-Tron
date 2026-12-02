param(
    [string]$CommitMsg = "chore: sync panteao skills and scripts"
)

$ErrorActionPreference = "Stop"
$RepoDir = Split-Path -Parent $PSScriptRoot
$PluginSrc = "C:\Users\user\.gemini\config\plugins\panteao-os"
$PluginDest = Join-Path $RepoDir "panteao-os"

# 1. Espelhar plugin silenciosamente (apenas deltas)
robocopy $PluginSrc $PluginDest /MIR /NFL /NDL /NJH /NJS /NC /NS /NP | Out-Null
if ($LASTEXITCODE -ge 8) { throw "Erro no robocopy (code $LASTEXITCODE)" }

# 2. Verificar se ha arquivos grandes (>500KB) nao ignorados antes do commit
Set-Location $RepoDir
$untrackedOrModified = git status --porcelain | ForEach-Object { $_.Substring(3).Trim() }
foreach ($file in $untrackedOrModified) {
    if ((Test-Path $file) -and ((Get-Item $file).Length -gt 512000)) {
        throw "Bloqueio FinOps: Arquivo > 500KB detectado ($file). Adicione ao .gitignore."
    }
}

# 3. Commit e Push silenciosos
$changes = (git status --porcelain | Measure-Object).Count
if ($changes -eq 0) {
    Write-Output "Files changed: 0`nPush: SKIPPED (clean)"
    exit 0
}

git add -A
git commit -m $CommitMsg --quiet
$hash = git rev-parse --short HEAD
git push --quiet

Write-Output "Files changed: $changes"
Write-Output "Commit: $hash"
Write-Output "Push: OK"
