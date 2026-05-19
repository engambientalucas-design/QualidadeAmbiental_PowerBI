import argparse
import csv
import getpass
import json
import os
from datetime import datetime
from pathlib import Path

import pyodbc


DEFAULT_VIEWS = {
    "conformidade_resultados": "dbo.VW_ConformidadeResultados",
    "resultados_fora_padrao": "dbo.VW_ResultadosForaDoPadrao",
    "ranking_parametros_criticos": "dbo.VW_RankingParametrosCriticos",
    "eficiencia_remocao_ete": "dbo.VW_EficienciaRemocaoETE",
}


def build_connection_string(args):
    driver = args.driver or os.getenv("QA_SQL_DRIVER", "ODBC Driver 17 for SQL Server")
    server = args.server or os.getenv("QA_SQL_SERVER", r".\SQLEXPRESS")
    database = args.database or os.getenv("QA_SQL_DATABASE", "QualidadeAmbiental")
    auth = (args.auth or os.getenv("QA_SQL_AUTH", "sql")).lower()

    base = (
        f"DRIVER={{{driver}}};"
        f"SERVER={server};"
        f"DATABASE={database};"
        "Encrypt=no;"
        "TrustServerCertificate=yes;"
    )

    if auth == "windows":
        return base + "Trusted_Connection=yes;"

    user = args.user or os.getenv("QA_SQL_USER", "codex_readonly")
    password = args.password or os.getenv("QA_SQL_PASSWORD")
    if not password:
        password = getpass.getpass(f"Senha do usuario SQL '{user}': ")

    return base + f"UID={user};PWD={password};"


def export_query(cursor, view_name, output_path):
    cursor.execute(f"SELECT * FROM {view_name};")
    columns = [column[0] for column in cursor.description]
    rows = cursor.fetchall()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8-sig") as csv_file:
        writer = csv.writer(csv_file, delimiter=";")
        writer.writerow(columns)
        for row in rows:
            writer.writerow(list(row))

    return {
        "view": view_name,
        "file": str(output_path),
        "columns": len(columns),
        "rows": len(rows),
    }


def main():
    parser = argparse.ArgumentParser(
        description="Exporta views oficiais do SQL Server para CSVs consumiveis pelo Power BI."
    )
    parser.add_argument("--server", default=None)
    parser.add_argument("--database", default=None)
    parser.add_argument("--driver", default=None)
    parser.add_argument("--auth", choices=["sql", "windows"], default=None)
    parser.add_argument("--user", default=None)
    parser.add_argument("--password", default=None)
    parser.add_argument("--output-dir", default="data/exports")
    parser.add_argument(
        "--views",
        nargs="*",
        default=list(DEFAULT_VIEWS.keys()),
        help="Chaves das views a exportar. Padrao: todas.",
    )
    args = parser.parse_args()

    selected = {}
    for key in args.views:
        if key not in DEFAULT_VIEWS:
            valid = ", ".join(DEFAULT_VIEWS)
            raise SystemExit(f"View desconhecida: {key}. Valores aceitos: {valid}")
        selected[key] = DEFAULT_VIEWS[key]

    output_dir = Path(args.output_dir)
    started_at = datetime.now().isoformat(timespec="seconds")
    results = []

    conn = pyodbc.connect(build_connection_string(args), timeout=10)
    try:
        cursor = conn.cursor()
        for key, view_name in selected.items():
            output_path = output_dir / f"{key}.csv"
            result = export_query(cursor, view_name, output_path)
            results.append(result)
            print(f"OK | {view_name} -> {output_path} | {result['rows']} linhas")
    finally:
        conn.close()

    manifest = {
        "generated_at": started_at,
        "source_database": args.database or os.getenv("QA_SQL_DATABASE", "QualidadeAmbiental"),
        "exports": results,
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = output_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"OK | Manifesto -> {manifest_path}")


if __name__ == "__main__":
    main()
