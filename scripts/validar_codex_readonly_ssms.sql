/*
    Validacao do login codex_readonly pelo SSMS.

    Execute este script depois de rodar setup_codex_readonly.sql.
*/

USE [master];
GO

SELECT
    name AS LoginName,
    is_disabled,
    type_desc AS LoginType,
    create_date,
    modify_date
FROM sys.server_principals
WHERE name = N'codex_readonly';
GO

USE [QualidadeAmbiental];
GO

SELECT
    dp.name AS DatabaseUser,
    dp.type_desc AS UserType,
    rp.name AS DatabaseRole
FROM sys.database_principals AS dp
LEFT JOIN sys.database_role_members AS drm
    ON drm.member_principal_id = dp.principal_id
LEFT JOIN sys.database_principals AS rp
    ON rp.principal_id = drm.role_principal_id
WHERE dp.name = N'codex_readonly';
GO

EXECUTE AS USER = N'codex_readonly';
GO

SELECT TOP (5)
    IdResultado,
    CodigoAmostra,
    DataColeta,
    NomeParametro,
    ValorResultado,
    ClassificacaoResultado
FROM dbo.VW_ConformidadeResultados
ORDER BY DataColeta, CodigoAmostra, NomeParametro;
GO

REVERT;
GO
