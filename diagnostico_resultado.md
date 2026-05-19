# Diagnostico de Conexao - QualidadeAmbiental Power BI

Data: 2026-05-15

## 1. Dependencias

| Item | Status | Evidencia |
| --- | --- | --- |
| Python 3.x | OK | `Python 3.14.4` via `C:\Users\lucas\AppData\Local\Python\pythoncore-3.14-64\python.exe` |
| `python --version` | Falhou no sandbox | `A sessao de logon especificada nao existe` |
| pyodbc | OK, instalado | `pyodbc 5.3.0` |
| ODBC Driver 17 for SQL Server | OK | Driver encontrado no registro ODBC |
| ODBC Driver 18 for SQL Server | OK | Driver tambem encontrado |
| Node.js | OK | `v24.15.0` |
| npm | OK | `11.12.1` via `npm.cmd` |
| `mcp-sqlserver` | Falhou | Pacote npm indisponivel: `Unpublished on 2025-04-14T06:48:44.013Z` |

Observacao: `npm` pelo PowerShell (`npm.ps1`) falhou por politica de execucao. O uso de `npm.cmd` funciona.

## 2. Resultado do script `validar_conexao.py`

Arquivo criado em:

```text
C:\Users\lucas\OneDrive\Documentos\QualidadeAmbiental_PowerBI\validar_conexao.py
```

### Teste 1 - Autenticacao SQL Server

Status: FALHOU.

Motivo principal reportado:

```text
[Microsoft][ODBC Driver 17 for SQL Server]A criptografia nao e suportada pelo cliente.
Provedor SSL: Credenciais nao disponiveis no pacote de seguranca
O cliente nao pode estabelecer a conexao.
```

Observacao: a senha real do usuario `codex_readonly` nao foi fornecida nesta sessao. O script permanece com `PASSWORD = "SUA_SENHA_AQUI"`.

### Teste 2 - Autenticacao Windows

Status: FALHOU.

Motivo principal reportado:

```text
[Microsoft][ODBC Driver 17 for SQL Server]A criptografia nao e suportada pelo cliente.
Provedor SSL: Credenciais nao disponiveis no pacote de seguranca
O cliente nao pode estabelecer a conexao.
```

### Teste 3 - Login `codex_readonly`

Status: FALHOU.

Nao foi possivel consultar `sys.server_principals`, pois a conexao Windows tambem falhou antes de abrir sessao no SQL Server.

Resultado do login:

```text
Indeterminado: nao foi possivel confirmar se existe, se esta habilitado ou seu tipo.
```

## 3. Configuracao MCP do Claude Desktop

Arquivo criado/atualizado:

```text
C:\Users\lucas\AppData\Roaming\Claude\claude_desktop_config.json
```

Bloco configurado:

```json
{
  "mcpServers": {
    "sqlserver": {
      "command": "mcp-sqlserver",
      "env": {
        "SQLSERVER_HOST": "localhost",
        "SQLSERVER_USER": "codex_readonly",
        "SQLSERVER_PASSWORD": "SUA_SENHA_AQUI",
        "SQLSERVER_DATABASE": "QualidadeAmbiental",
        "SQLSERVER_ENCRYPT": "false",
        "SQLSERVER_TRUST_CERT": "true"
      }
    }
  }
}
```

Status: configurado, mas ainda nao operacional porque:

- `SQLSERVER_PASSWORD` esta com placeholder.
- o pacote global `mcp-sqlserver` nao foi instalado, pois foi removido/despublicado do npm.

## 4. Proximos passos recomendados

1. Substituir `SUA_SENHA_AQUI` pela senha real do login `codex_readonly` em:
   - `validar_conexao.py`
   - `%APPDATA%\Claude\claude_desktop_config.json`
2. Usar a instancia confirmada no SSMS: `.\SQLEXPRESS`.
3. Manter `Encrypt=no`/`SQLSERVER_ENCRYPT=false` nas automacoes locais enquanto o ambiente nao exigir TLS.
4. Retestar usando ODBC Driver 18 se o erro de criptografia persistir.
5. Confirmar no SQL Server Management Studio se o login `codex_readonly` existe, esta habilitado e possui permissao de leitura no banco `QualidadeAmbiental`.
6. Identificar um pacote MCP SQL Server atualmente publicado ou instalar o servidor MCP a partir de um repositorio/tarball confiavel, ja que `mcp-sqlserver` foi despublicado do npm.
