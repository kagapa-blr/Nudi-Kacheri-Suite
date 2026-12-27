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

	Write-Host '[setup] Initializing and updating all submodules recursively'
	Invoke-Git @('submodule', 'update', '--init', '--recursive')

	Write-Host '[setup] Checking out default branch and pulling latest commits for all submodules'
	$submodulePaths = Invoke-Git @('submodule', 'foreach', '--recursive', '--quiet', 'echo $sm_path')
	foreach ($path in $submodulePaths) {
		if ([string]::IsNullOrWhiteSpace($path)) {
			continue
		}
		$fullPath = Join-Path $RepositoryPath $path
		if (-not (Test-Path -LiteralPath $fullPath)) {
			continue
		}
		Push-Location $fullPath
		try {
			$defaultBranch = (git config -f (Join-Path $RepositoryPath '.gitmodules') --get "submodule.$path.branch" 2>$null) -replace '"', ''
			if ([string]::IsNullOrWhiteSpace($defaultBranch)) {
				$defaultBranch = 'master'
			}
			Write-Host "[setup] $path -> $defaultBranch"
			git checkout $defaultBranch 2>$null | Out-Null
			git pull origin $defaultBranch 2>$null | Out-Null
		}
		catch {
			Write-Warning "Could not sync submodule '$path' to '$defaultBranch': $_"
		}
		finally {
			Pop-Location
		}
	}

	Write-Host '[setup] Verifying submodule checkout'
	Invoke-Git @('submodule', 'status', '--recursive')

	Write-Host '[setup] Repository and all nested submodules are ready.' -ForegroundColor Green
}
finally {
	Pop-Location
}
