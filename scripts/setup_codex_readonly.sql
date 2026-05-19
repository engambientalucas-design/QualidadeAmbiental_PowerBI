/*
    Setup do login/usuario somente leitura para automacoes locais.

    Como usar:
    1. Abra o SQL Server Management Studio.
    2. Conecte em .\SQLEXPRESS com uma conta administradora.
    3. Ajuste a senha abaixo.
    4. Execute este script.

    Observacao:
    O SQL Server precisa estar em modo de autenticacao mista
    se o login SQL `codex_readonly` for usado por Python/MCP.
*/

USE [master];
GO

IF NOT EXISTS (
    SELECT 1
    FROM sys.server_principals
    WHERE name = N'codex_readonly'
)
BEGIN
    CREATE LOGIN [codex_readonly]
    WITH PASSWORD = N'TROQUE_ESTA_SENHA_FORTE_AQUI',
         CHECK_POLICY = ON,
         CHECK_EXPIRATION = OFF;
END
ELSE
BEGIN
    ALTER LOGIN [codex_readonly] ENABLE;
END
GO

USE [QualidadeAmbiental];
GO

IF NOT EXISTS (
    SELECT 1
    FROM sys.database_principals
    WHERE name = N'codex_readonly'
)
BEGIN
    CREATE USER [codex_readonly] FOR LOGIN [codex_readonly];
END
GO

ALTER ROLE [db_datareader] ADD MEMBER [codex_readonly];
GO

GRANT VIEW DEFINITION TO [codex_readonly];
GO

SELECT
    sp.name AS LoginName,
    sp.is_disabled,
    sp.type_desc AS LoginType,
    dp.name AS DatabaseUser,
    DB_NAME() AS DatabaseName
FROM master.sys.server_principals AS sp
LEFT JOIN sys.database_principals AS dp
    ON dp.sid = sp.sid
WHERE sp.name = N'codex_readonly';
GO
