import json
from pathlib import Path

from django.http import Http404
from django.shortcuts import render

BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / "reports"

CHECK_DESCRIPTIONS = {
    "connections_total": "Número total de conexiones activas al servidor de base de datos.",
    "idle_in_transaction": "Cantidad de conexiones que están en estado 'idle in transaction', lo que puede indicar transacciones abiertas sin finalizar.",
    "long_running_queries": "Consultas que llevan ejecutándose durante un período prolongado.",
    "waiting_locks": "Consultas que están esperando adquirir un lock sobre recursos de la base de datos.",
    "dead_tuples_hotspots": "Tablas con alto número de tuplas muertas, lo que puede indicar necesidad de VACUUM.",
    "database_size_bytes": "Tamaño total de la base de datos en bytes.",
    "high_seq_scans_tables": "Tablas que presentan alto número de sequential scans, lo que puede indicar falta de índices.",
    "pg_stat_statements_top_total_time": "Consultas que acumulan mayor tiempo total de ejecución según pg_stat_statements."
}

def get_report_files():
    return sorted(REPORTS_DIR.glob("health_*.json"), reverse=True)


def load_json_file(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def build_summary(data):
    checks = data.get("checks", [])

    total_checks = len(checks)
    ok_count = sum(1 for c in checks if c.get("status") == "OK")
    warn_count = sum(1 for c in checks if c.get("status") == "WARN")
    crit_count = sum(1 for c in checks if c.get("status") == "CRIT")

    return {
        "total_checks": total_checks,
        "ok_count": ok_count,
        "warn_count": warn_count,
        "crit_count": crit_count,
    }


def build_report_context(report_path):
    data = load_json_file(report_path)
    summary = build_summary(data)
    top_queries = data.get("queries", {}).get("top_total_exec_time", [])[:10]
    checks = data.get("checks", [])

    return {
        "report_name": report_path.name,
        "data": data,
        "summary": summary,
        "checks": checks,
        "top_queries": top_queries,
        "check_descriptions": CHECK_DESCRIPTIONS,
    }


def dashboard(request):
    report_files = get_report_files()

    if not report_files:
        return render(
            request,
            "monitor/dashboard.html",
            {"error": "No hay reportes JSON disponibles en la carpeta reports."},
        )

    latest_report = report_files[0]
    context = build_report_context(latest_report)
    context["is_detail_view"] = False

    return render(request, "monitor/dashboard.html", context)


def reportes(request):
    report_files = get_report_files()

    rows = []
    for path in report_files:
        try:
            data = load_json_file(path)
            summary = build_summary(data)

            rows.append({
                "filename": path.name,
                "database": data.get("database", "-"),
                "server_version": data.get("server_version", "-"),
                "timestamp_utc": data.get("timestamp_utc", "-"),
                "ok_count": summary["ok_count"],
                "warn_count": summary["warn_count"],
                "crit_count": summary["crit_count"],
                "total_checks": summary["total_checks"],
            })
        except Exception:
            rows.append({
                "filename": path.name,
                "database": "Error al leer archivo",
                "server_version": "-",
                "timestamp_utc": "-",
                "ok_count": "-",
                "warn_count": "-",
                "crit_count": "-",
                "total_checks": "-",
            })

    return render(request, "monitor/reportes.html", {"reportes": rows})


def detalle_reporte(request, filename):
    report_path = REPORTS_DIR / filename

    if not report_path.exists() or report_path.suffix.lower() != ".json":
        raise Http404("El reporte solicitado no existe.")

    context = build_report_context(report_path)
    context["is_detail_view"] = True

    return render(request, "monitor/dashboard.html", context)