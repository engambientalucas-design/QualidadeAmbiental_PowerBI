param(
    [string]$SqlPassword = $env:QA_SQL_PASSWORD
)

$configDir = Join-Path $env:APPDATA "Claude"
$configPath = Join-Path $configDir "claude_desktop_config.json"

if (-not (Test-Path -LiteralPath $configDir)) {
    New-Item -ItemType Directory -Path $configDir -Force | Out-Null
}

if (Test-Path -LiteralPath $configPath) {
    $raw = Get-Content -LiteralPath $configPath -Raw
    if ([string]::IsNullOrWhiteSpace($raw)) {
        $config = [pscustomobject]@{}
    }
    else {
        $config = $raw | ConvertFrom-Json
    }
}
else {
    $config = [pscustomobject]@{}
}

if (-not ($config.PSObject.Properties.Name -contains "mcpServers")) {
    $config | Add-Member -MemberType NoteProperty -Name "mcpServers" -Value ([pscustomobject]@{})
}

$sqlserverConfig = [pscustomobject]@{
    command = "mcp-sqlserver"
    env = [pscustomobject]@{
        SQLSERVER_HOST = ".\SQLEXPRESS"
        SQLSERVER_USER = "codex_readonly"
        SQLSERVER_PASSWORD = $(if ($SqlPassword) { $SqlPassword } else { "SUA_SENHA_AQUI" })
        SQLSERVER_DATABASE = "QualidadeAmbiental"
        SQLSERVER_ENCRYPT = "false"
        SQLSERVER_TRUST_CERT = "true"
    }
}

if ($config.mcpServers.PSObject.Properties.Name -contains "sqlserver") {
    $config.mcpServers.sqlserver = $sqlserverConfig
}
else {
    $config.mcpServers | Add-Member -MemberType NoteProperty -Name "sqlserver" -Value $sqlserverConfig
}

$config | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath $configPath -Encoding UTF8

Write-Output "Configuração MCP atualizada em: $configPath"
