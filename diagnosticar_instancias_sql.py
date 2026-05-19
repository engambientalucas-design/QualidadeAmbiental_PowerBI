import pyodbc

DATABASE = "QualidadeAmbiental"

SERVERS = [
    "localhost",
    ".",
    r"localhost\SQLEXPRESS",
    r".\SQLEXPRESS",
    r"lpc:.\SQLEXPRESS",
    r"np:\\.\pipe\MSSQL$SQLEXPRESS\sql\query",
]

DRIVERS = [
    "ODBC Driver 17 for SQL Server",
    "ODBC Driver 18 for SQL Server",
]

print("=" * 70)
print("Diagnostico de instancias SQL Server para automacoes Power BI")
print("=" * 70)

for driver in DRIVERS:
    print(f"\nDriver: {driver}")
    for server in SERVERS:
        print(f"  Testando servidor: {server}")
        try:
            conn = pyodbc.connect(
                f"DRIVER={{{driver}}};"
                f"SERVER={server};"
                f"DATABASE={DATABASE};"
                "Trusted_Connection=yes;"
                "Encrypt=no;"
                "TrustServerCertificate=yes;",
                timeout=5,
            )
            cur = conn.cursor()
            version = cur.execute("SELECT @@VERSION").fetchone()[0].splitlines()[0]
            count = cur.execute(
                "SELECT COUNT(*) FROM dbo.VW_ConformidadeResultados"
            ).fetchone()[0]
            print(f"    OK | {version}")
            print(f"    OK | dbo.VW_ConformidadeResultados: {count} linhas")
            conn.close()
        except Exception as exc:
            print(f"    FALHOU | {exc}")
