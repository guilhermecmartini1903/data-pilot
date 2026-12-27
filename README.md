# Data Pilot

Painel de vendas em Python com Streamlit e Plotly integrado a um agente com tool calling via OpenRouter (`openrouter/free`). O Python calcula as métricas; o modelo apenas escolhe a ferramenta e explica o resultado.

## Origem dos dados
Base inicial em `data/sales.csv`, higienizada pelo ETL para `data/sales_clean.csv` com separador `;` e vírgula decimal.

## Instalação e execução
1. Clonar o repositório `https://github.com/guilhermecmartini1903/data-pilot.git`
2. Criar e ativar o ambiente virtual `.venv`
3. Instalar dependências com `pip install -r requirements.txt`
4. Copiar `.env.example` para `.env` e preencher `OPENROUTER_API_KEY` e `OPENROUTER_MODEL=openrouter/free`
5. Executar o ETL e iniciar `streamlit run src/app.py`

## Prints
- `prints/painel.png`
- `prints/chat.png`
