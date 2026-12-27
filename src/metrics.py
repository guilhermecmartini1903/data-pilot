import pandas as pd
from src.etl import load_clean_data

def _completed_df(df: pd.DataFrame | None = None, category: str | None = None) -> pd.DataFrame:
    base = load_clean_data() if df is None else df.copy()
    if category and category.lower() != "todas":
        base = base[base["category"].str.lower() == category.strip().lower()]
    return base[base["status"] == "concluido"]

def total_revenue(category: str | None = None) -> dict:
    completed = _completed_df(category=category)
    return {"categoria": category or "Todas", "receita_total": round(float(completed["revenue"].sum()), 2)}

def total_orders(category: str | None = None) -> dict:
    completed = _completed_df(category=category)
    return {"categoria": category or "Todas", "pedidos_concluidos": int(completed["order_id"].nunique())}

def average_ticket(category: str | None = None) -> dict:
    completed = _completed_df(category=category)
    orders = int(completed["order_id"].nunique())
    revenue = float(completed["revenue"].sum())
    return {"categoria": category or "Todas", "ticket_medio": round((revenue / orders) if orders else 0.0, 2)}

def unique_customers(category: str | None = None) -> dict:
    completed = _completed_df(category=category)
    return {"categoria": category or "Todas", "clientes_unicos": int(completed["customer_id"].nunique())}

def cancellation_rate(category: str | None = None) -> dict:
    base = load_clean_data()
    if category and category.lower() != "todas":
        base = base[base["category"].str.lower() == category.strip().lower()]
    total_all = int(base["order_id"].nunique())
    canceled = int(base[base["status"] == "cancelado"]["order_id"].nunique())
    rate = (canceled / total_all * 100) if total_all else 0.0
    return {"categoria": category or "Todas", "pedidos_cancelados": canceled, "total_pedidos": total_all, "taxa_cancelamento_pct": round(rate, 2)}

def average_revenue_per_customer(category: str | None = None) -> dict:
    completed = _completed_df(category=category)
    revenue = float(completed["revenue"].sum())
    customers = int(completed["customer_id"].nunique())
    return {"categoria": category or "Todas", "receita_media_por_cliente": round((revenue / customers) if customers else 0.0, 2)}

def monthly_revenue(category: str | None = None) -> pd.DataFrame:
    completed = _completed_df(category=category)
    return completed.groupby("year_month", as_index=False)["revenue"].sum().sort_values("year_month")

def top_cities_revenue(category: str | None = None, limit: int = 5) -> pd.DataFrame:
    completed = _completed_df(category=category)
    return completed.groupby("city", as_index=False)["revenue"].sum().sort_values("revenue", ascending=False).head(limit)

def revenue_by_period(start_date: str, end_date: str, category: str | None = None) -> dict:
    completed = _completed_df(category=category)
    start = pd.to_datetime(start_date)
    end = pd.to_datetime(end_date)
    filtered = completed[(completed["date"] >= start) & (completed["date"] <= end)]
    return {
        "periodo_inicio": start.strftime("%Y-%m-%d"),
        "periodo_fim": end.strftime("%Y-%m-%d"),
        "categoria": category or "Todas",
        "receita_periodo": round(float(filtered["revenue"].sum()), 2),
        "pedidos_concluidos": int(filtered["order_id"].nunique()),
    }
