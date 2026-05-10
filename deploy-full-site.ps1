# =============================================================================
# CentreKey FULL site -> Cloudflare Pages (overwrites existing project)
# =============================================================================
# One-shot: fetches all hot-linked Pollinations images locally, rewrites HTML,
# then deploys this folder as a new production deployment of the existing
# 'centrekey-website' Pages project (same URL stays live).
#
# Run from this folder in PowerShell:
#   .\deploy-full-site.ps1
#
# If PowerShell blocks the script, run this once first in the same window:
#   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
# =============================================================================

$ErrorActionPreference = "Stop"
$ProjectName = "centrekey-website"
$Branch      = "production"
$Root        = $PSScriptRoot

Set-Location $Root

# Refresh PATH from system+user
$env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")

Write-Host ""
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host " CentreKey FULL -> Cloudflare Pages" -ForegroundColor Cyan
Write-Host " Project: $ProjectName  (branch: $Branch)" -ForegroundColor Cyan
Write-Host " Folder : $Root" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

# --- Check Node & Wrangler -------------------------------------------------
if (-not (Get-Command node -ErrorAction SilentlyContinue)) {
    Write-Host "Node.js not on PATH. Install from https://nodejs.org and reopen PowerShell." -ForegroundColor Red
    exit 1
}
Write-Host "Node:     $(node --version)" -ForegroundColor Green

if (-not (Get-Command wrangler -ErrorAction SilentlyContinue)) {
    Write-Host "Wrangler not on PATH. Installing globally..." -ForegroundColor Yellow
    npm install -g wrangler
    if (-not (Get-Command wrangler -ErrorAction SilentlyContinue)) {
        Write-Host "Wrangler install failed. Try: npm install -g wrangler" -ForegroundColor Red
        exit 1
    }
}
Write-Host "Wrangler: $(wrangler --version)" -ForegroundColor Green
Write-Host ""

# --- 1. Self-host images ---------------------------------------------------
Write-Host "[1/2] Fetching Pollinations images and rewriting HTML..." -ForegroundColor Yellow
Write-Host "      (This downloads ~74 images. Takes 1-3 minutes.)" -ForegroundColor DarkGray
Write-Host ""
node scripts\fetch-images.mjs
if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "Image fetch reported errors. Re-run this script to retry just the failed ones." -ForegroundColor Red
    Write-Host "(Already-downloaded images are skipped on retry.)" -ForegroundColor DarkGray
    exit 1
}
Write-Host ""
Write-Host "Images self-hosted." -ForegroundColor Green
Write-Host ""

# --- 2. Deploy --------------------------------------------------------------
Write-Host "[2/2] Deploying to Cloudflare Pages project '$ProjectName'..." -ForegroundColor Yellow
Write-Host ""
wrangler pages deploy . --project-name $ProjectName --branch $Branch
if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "Deploy failed. See output above." -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "==========================================" -ForegroundColor Green
Write-Host " Done. The deploy URL prints above." -ForegroundColor Green
Write-Host " Stable URL: https://centrekey-website.pages.dev" -ForegroundColor Green
Write-Host "==========================================" -ForegroundColor Green
Write-Host ""
