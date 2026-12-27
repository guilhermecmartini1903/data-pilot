from src.metrics import (
    average_revenue_per_customer, average_ticket, cancellation_rate,
    revenue_by_period, top_cities_revenue, total_orders, total_revenue, unique_customers,
)

TOOLS_SCHEMA = [
    {"type": "function", "function": {"name": "total_revenue", "description": "Receita total de pedidos concluídos.", "parameters": {"type": "object", "properties": {"category": {"type": "string"}}, "required": []}}},
    {"type": "function", "function": {"name": "total_orders", "description": "Total de pedidos concluídos.", "parameters": {"type": "object", "properties": {"category": {"type": "string"}}, "required": []}}},
    {"type": "function", "function": {"name": "average_ticket", "description": "Ticket médio de pedidos concluídos.", "parameters": {"type": "object", "properties": {"category": {"type": "string"}}, "required": []}}},
    {"type": "function", "function": {"name": "unique_customers", "description": "Clientes únicos com pedidos concluídos.", "parameters": {"type": "object", "properties": {"category": {"type": "string"}}, "required": []}}},
    {"type": "function", "function": {"name": "cancellation_rate", "description": "Taxa percentual de cancelamento.", "parameters": {"type": "object", "properties": {"category": {"type": "string"}}, "required": []}}},
    {"type": "function", "function": {"name": "average_revenue_per_customer", "description": "Receita média por cliente único.", "parameters": {"type": "object", "properties": {"category": {"type": "string"}}, "required": []}}},
    {"type": "function", "function": {"name": "top_cities_revenue", "description": "Cidades com maior receita.", "parameters": {"type": "object", "properties": {"category": {"type": "string"}, "limit": {"type": "integer"}}, "required": []}}},
    {"type": "function", "function": {"name": "revenue_by_period", "description": "Receita e pedidos entre datas YYYY-MM-DD.", "parameters": {"type": "object", "properties": {"start_date": {"type": "string"}, "end_date": {"type": "string"}, "category": {"type": "string"}}, "required": ["start_date", "end_date"]}}},
]

TOOL_REGISTRY = {
    "total_revenue": total_revenue,
    "total_orders": total_orders,
    "average_ticket": average_ticket,
    "unique_customers": unique_customers,
    "cancellation_rate": cancellation_rate,
    "average_revenue_per_customer": average_revenue_per_customer,
    "top_cities_revenue": lambda **kwargs: top_cities_revenue(**kwargs).to_dict(orient="records"),
    "revenue_by_period": revenue_by_period,
}
