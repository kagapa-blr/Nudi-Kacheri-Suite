[CmdletBinding()]
param(
	[string]$RepositoryPath = $PSScriptRoot
)

$ErrorActionPreference = 'Stop'

function Invoke-Git {
	param(
		[Parameter(Mandatory = $true)]
		[string[]]$Arguments
	)

	& git @Arguments
	if ($LASTEXITCODE -ne 0) {
		throw "Git command failed with exit code ${LASTEXITCODE}: git $($Arguments -join ' ')"
	}
}

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
	throw 'Git was not found. Install Git for Windows and run setup.ps1 again.'
}

$RepositoryPath = [System.IO.Path]::GetFullPath($RepositoryPath)
$GitDirectory = Join-Path $RepositoryPath '.git'
$GitModulesFile = Join-Path $RepositoryPath '.gitmodules'

if (-not (Test-Path -LiteralPath $GitDirectory)) {
	throw "The repository was not found at '$RepositoryPath'. Run this script from the cloned repository root."
}

if (-not (Test-Path -LiteralPath $GitModulesFile)) {
	throw "The .gitmodules file was not found at '$RepositoryPath'."
}

Push-Location $RepositoryPath
try {
	Write-Host "[setup] Repository: $RepositoryPath"
	Write-Host '[setup] Synchronizing submodule URLs'
	Invoke-Git @('submodule', 'sync', '--recursive')

	Write-Host '[setup] Cloning and updating all submodules recursively'
	Invoke-Git @('submodule', 'update', '--init', '--recursive')

	Write-Host '[setup] Verifying submodule checkout'
	Invoke-Git @('submodule', 'status', '--recursive')

	Write-Host '[setup] Repository and all nested submodules are ready.' -ForegroundColor Green
}
finally {
	Pop-Location
}
