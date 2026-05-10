# =============================================================================
# CentreKey FULL site -> stage for GitHub push
# =============================================================================
# Local prep for GitHub-connected Cloudflare Pages:
#   1. Refreshes PATH
#   2. Verifies node + git are installed
#   3. Self-hosts all Pollinations images
#   4. git init / add / commit / rename branch to main
#
# Run from this folder in PowerShell:
#   .\setup-for-github.ps1
#
# If PowerShell blocks the script:
#   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
# =============================================================================

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

# Refresh PATH so freshly installed tools are picked up
$env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")

Write-Host ""
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host " CentreKey -> GitHub setup" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

# --- Tooling checks --------------------------------------------------------
if (-not (Get-Command node -ErrorAction SilentlyContinue)) {
    Write-Host "Node.js not on PATH. Install from https://nodejs.org and reopen PowerShell." -ForegroundColor Red
    exit 1
}
Write-Host "Node:     $(node --version)" -ForegroundColor Green

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Host "git not on PATH. Install Git for Windows from https://git-scm.com/download/win" -ForegroundColor Red
    Write-Host "then close and reopen PowerShell, then re-run this script." -ForegroundColor Red
    exit 1
}
Write-Host "Git:      $(git --version)" -ForegroundColor Green

# --- Git identity ----------------------------------------------------------
$gitName  = git config user.name
$gitEmail = git config user.email
if (-not $gitName -or -not $gitEmail) {
    Write-Host ""
    Write-Host "Git user.name / user.email not set globally. Setting locally for this repo." -ForegroundColor Yellow
    if (-not $gitName)  { $gitName  = Read-Host "  Your name (e.g. Dan Henderson)" }
    if (-not $gitEmail) { $gitEmail = Read-Host "  Your email (use your GitHub email)" }
}
Write-Host ""

# --- 1. Self-host images ---------------------------------------------------
Write-Host "[1/3] Fetching Pollinations images and rewriting HTML..." -ForegroundColor Yellow
Write-Host "      ~74 images, 1 to 3 minutes." -ForegroundColor DarkGray
Write-Host ""
node scripts\fetch-images.mjs
if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "Image fetch had errors. Already-downloaded files are skipped on retry." -ForegroundColor Red
    Write-Host "Re-run this script to retry just the failed ones." -ForegroundColor Red
    exit 1
}
Write-Host ""

# --- 2. Git init + first commit -------------------------------------------
Write-Host "[2/3] Initializing local git repo..." -ForegroundColor Yellow

if (-not (Test-Path ".git")) {
    git init | Out-Null
}

git config user.name  "$gitName"
git config user.email "$gitEmail"

if (-not (Test-Path ".gitignore")) {
@"
# OS / editor
.DS_Store
Thumbs.db
.vscode/
.idea/

# Dev tooling
node_modules/
.wrangler/
.dev.vars

# Python helper bytecode
scripts/__pycache__/
*.pyc
"@ | Out-File -Encoding ASCII .gitignore
    Write-Host "  wrote .gitignore" -ForegroundColor DarkGray
}

git add .
$staged = (git diff --cached --name-only | Measure-Object -Line).Lines
if ($staged -eq 0) {
    Write-Host "  nothing to commit (already committed?)" -ForegroundColor DarkGray
} else {
    git commit -m "Initial site (full content + self-hosted images)" | Out-Null
    Write-Host "  committed $staged files" -ForegroundColor Green
}

git branch -M main
Write-Host "  branch: main" -ForegroundColor Green
Write-Host ""

# --- 3. Next-step instructions --------------------------------------------
Write-Host "[3/3] Now finish on GitHub + Cloudflare:" -ForegroundColor Yellow
Write-Host ""
Write-Host "------------------------------------------" -ForegroundColor Cyan
Write-Host " STEP A - Create the GitHub repo (manual)" -ForegroundColor Cyan
Write-Host "------------------------------------------" -ForegroundColor Cyan
Write-Host '  1. Go to https://github.com/new'
Write-Host '  2. Repository name: centrekey-site'
Write-Host '  3. Visibility: Private (recommended) or Public'
Write-Host '  4. DO NOT add README, gitignore, or license (start empty)'
Write-Host '  5. Click Create repository'
Write-Host ''
Write-Host '  GitHub will then show a URL like:'
Write-Host '    https://github.com/YOUR-USERNAME/centrekey-site.git' -ForegroundColor White
Write-Host ''
Write-Host "------------------------------------------" -ForegroundColor Cyan
Write-Host " STEP B - Push (paste in PowerShell)" -ForegroundColor Cyan
Write-Host "------------------------------------------" -ForegroundColor Cyan
Write-Host '  Replace YOUR-USERNAME with your actual GitHub username:'
Write-Host ''
Write-Host '    git remote add origin https://github.com/YOUR-USERNAME/centrekey-site.git' -ForegroundColor White
Write-Host '    git push -u origin main' -ForegroundColor White
Write-Host ''
Write-Host '  First push will pop up a browser to log into GitHub. Approve.'
Write-Host ''
Write-Host "------------------------------------------" -ForegroundColor Cyan
Write-Host " STEP C - Connect Cloudflare Pages (manual)" -ForegroundColor Cyan
Write-Host "------------------------------------------" -ForegroundColor Cyan
Write-Host '  1. https://dash.cloudflare.com'
Write-Host '  2. Workers and Pages > Create > Pages > Connect to Git'
Write-Host '  3. Authorize GitHub, pick centrekey-site'
Write-Host '  4. Build settings:'
Write-Host '       Framework preset:        None'
Write-Host '       Build command:           (leave blank)'
Write-Host '       Build output directory:  /'
Write-Host '       Production branch:       main'
Write-Host '  5. Save and Deploy. About 30 seconds, you get a *.pages.dev URL.'
Write-Host ''
Write-Host '  Then in Pages > Settings:'
Write-Host '    - Environment variables: RESEND_API_KEY, FROM_EMAIL, TO_EMAIL'
Write-Host '    - Custom domains: add centrekey.com and www.centrekey.com'
Write-Host '    - (Optional) KV namespace binding: LEADS_KV'
Write-Host ''
Write-Host '  Full env-var details are in README.md.'
Write-Host ''
Write-Host "==========================================" -ForegroundColor Green
Write-Host " Local prep done. Push when ready." -ForegroundColor Green
Write-Host "==========================================" -ForegroundColor Green
Write-Host ""
