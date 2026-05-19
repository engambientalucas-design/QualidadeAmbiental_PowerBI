import getpass
import os
import sys, subprocess
subprocess.check_call([sys.executable, "-m", "pip", "install", "pyodbc", "-q"])
import pyodbc

SERVER   = os.getenv("QA_SQL_SERVER", r".\SQLEXPRESS")
DATABASE = os.getenv("QA_SQL_DATABASE", "QualidadeAmbiental")
USER     = os.getenv("QA_SQL_USER", "codex_readonly")
PASSWORD = os.getenv("QA_SQL_PASSWORD")
if not PASSWORD:
    PASSWORD = getpass.getpass(f"Senha do usuario SQL '{USER}': ")

print("=" * 50)

# Teste 1: Auth SQL
print("[1] Autenticação SQL Server (usuario/senha)...")
try:
    c = pyodbc.connect(
        f"DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={SERVER};"
        f"DATABASE={DATABASE};UID={USER};PWD={PASSWORD};Encrypt=no;TrustServerCertificate=yes;",
        timeout=5)
    print("  OK:", c.cursor().execute("SELECT @@VERSION").fetchone()[0][:60])
    c.close()
except Exception as e:
    print("  FALHOU:", e)

# Teste 2: Auth Windows
print("[2] Autenticação Windows (Trusted_Connection)...")
try:
    c2 = pyodbc.connect(
        f"DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={SERVER};"
        f"DATABASE={DATABASE};Trusted_Connection=yes;Encrypt=no;TrustServerCertificate=yes;",
        timeout=5)
    dbs = [r[0] for r in c2.cursor().execute("SELECT name FROM sys.databases ORDER BY name").fetchall()]
    print("  OK - Bancos:", dbs)
    c2.close()
except Exception as e:
    print("  FALHOU:", e)

# Teste 3: Verifica login codex_readonly
print("[3] Verificando login 'codex_readonly'...")
try:
    c3 = pyodbc.connect(
        f"DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={SERVER};"
        f"Trusted_Connection=yes;Encrypt=no;TrustServerCertificate=yes;",
        timeout=5)
    row = c3.cursor().execute(
        "SELECT name, is_disabled, type_desc FROM sys.server_principals WHERE name = 'codex_readonly'"
    ).fetchone()
    if row:
        print(f"  Login: {row[0]} | {'DESABILITADO' if row[1] else 'HABILITADO'} | {row[2]}")
    else:
        print("  Login 'codex_readonly' NAO EXISTE no servidor")
    c3.close()
except Exception as e:
    print("  FALHOU:", e)
