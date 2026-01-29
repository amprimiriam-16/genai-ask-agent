from fastapi import APIRouter
from app.data_access import query_div_last_month

router = APIRouter()

@router.post("/tools/run_sql_query")
def run_sql_query(query: str, product: str = "Product A", region: str = "EU"):
    rows = query_div_last_month(product, region)
    return {"rows": rows, "columns": list(rows[0].keys()) if rows else []}

@router.get("/tools/get_kpi_def")
def get_kpi_def(name: str = "DIV"):
    defs = {
        "DIV": "Days of Inventory Valued—inventory days based on valued stock.",
        "OIV": "Operative Inventory Valued—daily inventory value measure.",
        "DR":  "Delivery Reliability—on-time/in-full delivery metric."
    }
    return {"kpi": name, "definition": defs.get(name, "Unknown KPI")}
