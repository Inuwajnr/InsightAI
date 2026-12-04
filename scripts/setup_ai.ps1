$ErrorActionPreference = "Stop"

$Model = "qwen3:8b"
$InstallerUrl = "https://ollama.com/download/OllamaSetup.exe"
$InstallerPath = Join-Path $env:TEMP "OllamaSetup.exe"
$OllamaExe = $null

function Find-Ollama {
    $Command = Get-Command ollama.exe -ErrorAction SilentlyContinue

    if ($Command) {
        return $Command.Source
    }

    $PossiblePaths = @(
        "$env:LOCALAPPDATA\Programs\Ollama\ollama.exe",
        "$env:ProgramFiles\Ollama\ollama.exe"
    )

    foreach ($Path in $PossiblePaths) {
        if (Test-Path $Path) {
            return $Path
        }
    }

    return $null
}

function Test-OllamaService {
    try {
        $null = Invoke-RestMethod `
            -Uri "http://127.0.0.1:11434/api/tags" `
            -TimeoutSec 3

        return $true
    }
    catch {
        return $false
    }
}

Write-Host ""
Write-Host "===================================="
Write-Host "       InsightAI AI Setup"
Write-Host "===================================="
Write-Host ""

try {
    # STEP 1: Detect Ollama
    Write-Host "Checking Ollama installation..."

    $OllamaExe = Find-Ollama

    # STEP 2: Install Ollama if missing
    if (-not $OllamaExe) {

        Write-Host "Ollama is not installed."
        Write-Host "Downloading the official installer..."

        Invoke-WebRequest `
            -Uri $InstallerUrl `
            -OutFile $InstallerPath `
            -UseBasicParsing

        Write-Host "Starting Ollama installer..."

        $Process = Start-Process `
            -FilePath $InstallerPath `
            -Wait `
            -PassThru

        Remove-Item $InstallerPath -Force -ErrorAction SilentlyContinue

        if ($Process.ExitCode -ne 0) {
            throw "Ollama installation did not complete successfully."
        }

        Start-Sleep -Seconds 5

        $OllamaExe = Find-Ollama

        if (-not $OllamaExe) {
            throw "Ollama was not detected after installation. Please restart Windows and try again."
        }
    }

    Write-Host "Ollama detected successfully."

    # STEP 3: Check whether Ollama service is running
    Write-Host ""
    Write-Host "Checking Ollama service..."

    if (-not (Test-OllamaService)) {

        Write-Host "Starting Ollama service..."

        Start-Process `
            -FilePath $OllamaExe `
            -ArgumentList "serve" `
            -WindowStyle Hidden

        # Wait up to 60 seconds for the API
        $ServiceReady = $false

        for ($i = 0; $i -lt 30; $i++) {

            Start-Sleep -Seconds 2

            if (Test-OllamaService) {
                $ServiceReady = $true
                break
            }
        }

        if (-not $ServiceReady) {
            throw "Ollama service did not start. Please open Ollama manually and try again."
        }
    }

    Write-Host "Ollama service is running."

    # STEP 4: Check whether the model is installed
    Write-Host ""
    Write-Host "Checking AI model: $Model"

    $Models = & $OllamaExe list 2>&1

    if ($LASTEXITCODE -ne 0) {
        throw "Unable to retrieve the installed Ollama models."
    }

    $ModelExists = $Models | Select-String `
        -Pattern ("^\s*" + [regex]::Escape($Model) + "\s")

    # STEP 5: Download model if missing
    if ($ModelExists) {

        Write-Host "Model $Model is already installed."

    }
    else {

        Write-Host ""
        Write-Host "Downloading $Model..."
        Write-Host "This may take some time depending on your internet speed."

        & $OllamaExe pull $Model

        if ($LASTEXITCODE -ne 0) {
            throw "The Qwen model download failed."
        }
    }

    Write-Host ""
    Write-Host "===================================="
    Write-Host "AI SETUP COMPLETED SUCCESSFULLY"
    Write-Host "===================================="

}
catch {

    Write-Host ""
    Write-Host "===================================="
    Write-Host "AI SETUP COULD NOT BE COMPLETED"
    Write-Host "===================================="

    Write-Host $_.Exception.Message

    Write-Host ""
    Write-Host "You can still use InsightAI's core"
    Write-Host "data analysis features without AI."

}
finally {

    Remove-Item $InstallerPath -Force -ErrorAction SilentlyContinue

    Write-Host ""
    Read-Host "Press Enter to close this window"
}