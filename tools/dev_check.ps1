[CmdletBinding()]
param()

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
Push-Location -LiteralPath $repoRoot
try {
    $venvPython = Join-Path $repoRoot ".venv\Scripts\python.exe"
    if (Test-Path -LiteralPath $venvPython -PathType Leaf) {
        $pythonExe = $venvPython
    } else {
        $pythonExe = (Get-Command python -ErrorAction Stop).Source
    }

    $env:PYTHONUTF8 = "1"
    $env:PYTHONIOENCODING = "utf-8"

    function Invoke-PythonStep {
        param(
            [Parameter(Mandatory)]
            [string]$Label,
            [Parameter(Mandatory)]
            [string[]]$Arguments
        )

        Write-Host "==> $Label"
        & $script:pythonExe @Arguments
        if ($LASTEXITCODE -ne 0) {
            throw "$Label failed with exit code $LASTEXITCODE"
        }
    }

    Invoke-PythonStep -Label "Compile Python sources" -Arguments @(
        "-m", "compileall", "-q", "tools", "skills/voice-advisor/scripts", "tests"
    )
    Invoke-PythonStep -Label "Ruff (E9 + F on fork tools)" -Arguments @(
        "-m", "ruff", "check", "--select", "E9,F", "--target-version", "py311",
        "tools/check_links.py", "tests/test_fork_tools.py", "tests/test_cuda_device.py"
    )
    Invoke-PythonStep -Label "Pytest (upstream + fork tools)" -Arguments @(
        "-m", "pytest", "tests"
    )
    Invoke-PythonStep -Label "Check Markdown links" -Arguments @(
        "tools/check_links.py"
    )

    if ($env:GITHUB_ACTIONS -ne "true") {
        Write-Host "==> Check remotes and default repo"
        $origin = git remote get-url origin
        if ($LASTEXITCODE -ne 0 -or $origin -notmatch "github\.com[:/]SanHsien/voice-advisor(\.git)?/?$") {
            throw "origin must point to SanHsien/voice-advisor (got: $origin)"
        }
        $upstream = git remote get-url upstream
        if ($LASTEXITCODE -ne 0 -or $upstream -notmatch "github\.com[:/]kevintsai1202/voice-advisor(\.git)?/?$") {
            throw "upstream must point to kevintsai1202/voice-advisor (got: $upstream)"
        }
        $defaultRepo = gh repo set-default --view
        if ($LASTEXITCODE -ne 0 -or $defaultRepo.Trim() -ne "SanHsien/voice-advisor") {
            throw "Set default repo with: gh repo set-default SanHsien/voice-advisor (got: $defaultRepo)"
        }
    }

    Write-Host "WINDOWS DEV CHECK GREEN"
} finally {
    Pop-Location
}
