# Data Pilot

Painel de vendas em Python com Streamlit e Plotly integrado a um agente com tool calling via OpenRouter (`openrouter/free`). O Python calcula as métricas; o modelo apenas escolhe a ferramenta e explica o resultado.

## Origem dos dados
Base inicial em `data/sales.csv`, higienizada pelo ETL para `data/sales_clean.csv` com separador `;` e vírgula decimal.

## Instalação e execução

```bash
git clone [https://github.com/guilhermecmartini1903/data-pilot.git](https://github.com/guilhermecmartini1903/data-pilot.git)
cd data-pilot
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
