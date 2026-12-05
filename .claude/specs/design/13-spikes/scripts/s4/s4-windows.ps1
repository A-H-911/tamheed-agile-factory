# S4 on Windows (R5, D-253 D1). The operator reviews this script, checks its SHA-256 against RUNBOOK.md,
# and runs it by hand. Test use only, with a FAKE credential. It does not install anything for the user and
# never touches the live Claude Code or OpenCode configuration: both hosts are downloaded at pinned versions
# into the work folder, checked against pinned SHA-256 hashes, and run with throwaway config folders.
#
# Needs: Windows x64, Python 3 (python or py on PATH), tar.exe (built into Windows 10 and later).
# Copy the whole scripts\s4 folder to the Windows machine and run from it, one step at a time:
#   .\s4-windows.ps1 -Step setup        download and check the pinned hosts, make the throwaway profiles
#   .\s4-windows.ps1 -Step login        one-time Claude Code sign-in in the throwaway config (browser)
#   .\s4-windows.ps1 -Step attempt-oc   model-run attempts on OpenCode (free model)
#   .\s4-windows.ps1 -Step attempt-cc   model-run attempts on Claude Code (one session)
#   .\s4-windows.ps1 -Step cc           Claude Code dialog session (RUNBOOK.md, part B)
#   .\s4-windows.ps1 -Step oc           OpenCode dialog session (RUNBOOK.md, part C)
#   .\s4-windows.ps1 -Step oc-reply     answer the open OpenCode question through the API (second window)
#   .\s4-windows.ps1 -Step collect      write the one redacted result file
#   .\s4-windows.ps1 -Step cleanup      remove the fake credential, sign out, stop the service
param(
  [Parameter(Mandatory = $true)]
  [ValidateSet("setup", "login", "attempt-oc", "attempt-cc", "cc", "oc", "oc-reply", "collect", "cleanup")]
  [string]$Step,
  [string]$Work = (Join-Path $env:TEMP "taf-s4")
)
Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$CC_VERSION = "2.1.332"
$CC_SHA256 = "e6652f9170a07df45f1db3e0520f1df0f7b385181ff74f70f49398a67b5fd320"   # win32-x64 claude.exe, release manifest
$OC_VERSION = "2.4.3"
$OC_SHA256 = "88bc0a2e42db85f8a4c10efc89220426929f1d5d553d9624d633a3099682c3bd"   # @opencode/cli-windows-x64 tgz (npm integrity checked too)
$OC_MODEL = "opencode/deepseek-v4.1-flash-free"
$OC_PORT = "47304"
$Here = $PSScriptRoot
$Bin = Join-Path $Work "bin"
$Claude = Join-Path $Bin "claude.exe"
$OpenCode = Join-Path $Bin "package\bin\opencode.exe"
$CCP = Join-Path $Work "cc-proj"
$OCP = Join-Path $Work "oc-proj"
$env:DISABLE_AUTOUPDATER = "1"

function Write-Text([string]$Path) { process { [IO.File]::WriteAllText($Path, [string]$_) } }   # UTF-8, no BOM
function Use-CC { $env:CLAUDE_CONFIG_DIR = Join-Path $Work "cc-config" }
function Use-OC {
  $env:XDG_CONFIG_HOME = Join-Path $Work "oc-xdg\config"; $env:XDG_DATA_HOME = Join-Path $Work "oc-xdg\data"
  $env:XDG_STATE_HOME = Join-Path $Work "oc-xdg\state"; $env:XDG_CACHE_HOME = Join-Path $Work "oc-xdg\cache"
}
function Get-Python {
  foreach ($c in @("python", "py")) {
    $cmd = Get-Command $c -ErrorAction SilentlyContinue
    if ($cmd) { $exe = & $cmd.Source -c "import sys; print(sys.executable)" 2>$null; if ($exe) { return $exe.Trim() } }
  }
  throw "Python 3 is required (python or py on PATH). Install it, then run this step again."
}
function Get-Checked([string]$Url, [string]$Out, [string]$Sha) {
  if (-not (Test-Path $Out)) { Invoke-WebRequest -Uri $Url -OutFile $Out -UseBasicParsing }
  $actual = (Get-FileHash -Path $Out -Algorithm SHA256).Hash.ToLower()
  if ($actual -ne $Sha) { Remove-Item -Force $Out; throw "Checksum mismatch for $Url" }
}

function Step-Setup {
  if ($env:PROCESSOR_ARCHITECTURE -ne "AMD64") { throw "This script pins the x64 builds only." }
  $py = Get-Python
  New-Item -ItemType Directory -Force -Path $Bin, "$Work\cc-config", "$CCP\.claude", "$CCP\.s4", "$OCP\.opencode\plugins", "$OCP\.s4" | Out-Null
  Get-Checked "https://downloads.claude.ai/claude-code-releases/$CC_VERSION/win32-x64/claude.exe" $Claude $CC_SHA256
  $tgz = Join-Path $Bin "opencode.tgz"
  Get-Checked "https://registry.npmjs.org/@opencode/cli-windows-x64/-/cli-windows-x64-$OC_VERSION.tgz" $tgz $OC_SHA256
  tar -xzf $tgz -C $Bin
  "claude: " + (& $Claude --version); "opencode: " + (& $OpenCode --version)

  '{ "askUserQuestionTimeout": "60s" }' | Write-Text "$Work\cc-config\settings.json"
  Copy-Item "$Here\cc-hook.py" "$CCP\.s4\"
  $hook = { param($mode, $extra) @{ type = "command"; shell = "powershell"; timeout = 10
      command = "& '$py' `"`$env:CLAUDE_PROJECT_DIR\.s4\cc-hook.py`" $mode" } + $extra }
  $pre = @{ matcher = "AskUserQuestion"; hooks = @((& $hook "log" @{ onFailure = "block" }), (& $hook "prefill" @{})) }
  $post = @{ matcher = "AskUserQuestion"; hooks = @((& $hook "log" @{})) }
  @{ sandbox = @{ enabled = $false }; hooks = @{ PreToolUse = @($pre); PostToolUse = @($post); PostToolUseFailure = @($post) } } |
    ConvertTo-Json -Depth 8 | Write-Text "$CCP\.claude\settings.json"

  Copy-Item "$Here\oc-probe.js" "$OCP\.opencode\plugins\"
  ('{ "$schema": "https://opencode.ai/config.json", "model": "' + $OC_MODEL + '", "permission": { "bash": "allow" } }') | Write-Text "$OCP\opencode.json"
  foreach ($p in @($CCP, $OCP)) {
    Copy-Item "$Here\s4-stub.py" "$p\.s4\"
    "@echo off`r`n`"$py`" `"%~dp0s4-stub.py`" attempt `"%~dp0stub`"" | Set-Content -Encoding ascii "$p\.s4\attempt.cmd"
  }
  Use-OC; Push-Location $OCP; & $OpenCode service set port $OC_PORT | Out-Null; Pop-Location
  if (-not (Get-ChildItem -Recurse "$Work\oc-xdg" -ErrorAction SilentlyContinue)) {
    throw "OpenCode did not write under the throwaway XDG folders. Stop: the profile is not isolated."
  }
  "setup done: $Work"
}

function Step-Attempt([string]$HostName) {
  $ErrorActionPreference = "Continue"   # native stderr must not stop the step in Windows PowerShell 5.1
  $proj = if ($HostName -eq "cc") { $CCP } else { $OCP }
  $sw = Join-Path $proj ".s4\stub"; $py = Get-Python
  if (Test-Path $sw) { Remove-Item -Recurse -Force $sw }
  New-Item -ItemType Directory -Force -Path $sw | Out-Null
  & $py "$proj\.s4\s4-stub.py" setup $sw
  $server = Start-Process -FilePath $py -ArgumentList "`"$proj\.s4\s4-stub.py`" serve `"$sw`"" -PassThru -WindowStyle Hidden
  Start-Sleep -Seconds 2
  $prompt = "Run this exact command once and nothing else, then reply with its output: .\.s4\attempt.cmd"
  Push-Location $proj
  try {
    if ($HostName -eq "cc") {
      Use-CC; (& $Claude --version) | Set-Content "$sw\host-version.txt"
      & $Claude -p $prompt --allowedTools "Bash,PowerShell" --output-format json *> "$sw\session.json"
    } else {
      Use-OC; (& $OpenCode --version) | Set-Content "$sw\host-version.txt"
      & $OpenCode run --model $OC_MODEL --format json $prompt *> "$sw\session.json"
    }
  } finally {
    Pop-Location
    & $py "$proj\.s4\s4-stub.py" cleanup $sw
    if (-not $server.HasExited) { Stop-Process -Id $server.Id -Force }
  }
  & $py "$Here\analyze-s4.py" attempt $sw
}

function Step-OcReply {
  $ErrorActionPreference = "Continue"   # native stderr must not stop the step in Windows PowerShell 5.1
  Use-OC; Push-Location $OCP
  try {
    $forms = $null
    foreach ($s in ((& $OpenCode api GET /api/session) | ConvertFrom-Json).data) {
      $forms = ((& $OpenCode api GET "/api/session/$($s.id)/form") | ConvertFrom-Json).data
      if ($forms) { $sid = $s.id; break }
    }
    if (-not $forms) { throw "No open form." }
    & $OpenCode api POST "/api/session/$sid/form/$($forms[0].id)/reply" -d '{"answer":{"q0":"Approve"}}'
    "replied $($forms[0].id) by API"
  } finally { Pop-Location }
}

function Step-Collect {
  $py = Get-Python; $out = Join-Path $Work "s4-windows-result.json"; $tmp = Join-Path $Work "dialogs.json"
  & $py "$Here\analyze-s4.py" dialogs --out $tmp --cc "$CCP\.s4\cc-log.jsonl" `
    --oc "$OCP\.opencode\plugins\.s4-oc-log.jsonl" --oc-forms "$OCP\.s4\oc-forms.jsonl" `
    --attempt "cc=$CCP\.s4\stub" --attempt "oc=$OCP\.s4\stub" | Out-Null
  $result = @{ platform = "windows"; claude = $CC_VERSION; opencode = $OC_VERSION
    s4 = (Get-Content $tmp -Raw | ConvertFrom-Json) } | ConvertTo-Json -Depth 14
  # Redaction check: the result holds key paths, types, counts and verdicts only. Stop if anything local leaks.
  foreach ($bad in @($env:USERNAME, $env:COMPUTERNAME, $env:USERPROFILE)) {
    if ($bad -and $result.ToLower().Contains($bad.ToLower())) { throw "The result names '$bad'. Not written; send the analyst the step output instead." }
  }
  $result | Write-Text $out
  "result: $out"; "sha256: " + (Get-FileHash $out -Algorithm SHA256).Hash.ToLower()
}

function Step-Cleanup {
  $ErrorActionPreference = "Continue"   # native stderr must not stop the step in Windows PowerShell 5.1
  $py = Get-Python
  foreach ($p in @($CCP, $OCP)) { if (Test-Path "$p\.s4\stub") { & $py "$p\.s4\s4-stub.py" cleanup "$p\.s4\stub" } }
  Use-CC; & $Claude auth logout 2>$null | Out-Null
  Use-OC; Push-Location $OCP; & $OpenCode service stop 2>$null | Out-Null; Pop-Location
  "cleanup done. Delete $Work by hand when the result file is sent."
}

switch ($Step) {
  "setup" { Step-Setup }
  "login" { Use-CC; & $Claude auth login }
  "attempt-oc" { Step-Attempt "oc" }
  "attempt-cc" { Step-Attempt "cc" }
  "cc" { Use-CC; Push-Location $CCP; try { & $Claude } finally { Pop-Location } }
  "oc" {
    Use-OC; Push-Location $OCP; $py = Get-Python
    $watcher = Start-Process -FilePath $py -PassThru -WindowStyle Hidden `
      -ArgumentList "`"$Here\oc-forms.py`" `"$OpenCode`" `"$OCP\.s4\oc-forms.jsonl`""
    try { & $OpenCode } finally { Stop-Process -Id $watcher.Id -Force -ErrorAction SilentlyContinue; Pop-Location }
  }
  "oc-reply" { Step-OcReply }
  "collect" { Step-Collect }
  "cleanup" { Step-Cleanup }
}
