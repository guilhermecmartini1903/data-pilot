import json, os, requests
from dotenv import load_dotenv
from src.tools import TOOL_REGISTRY, TOOLS_SCHEMA

load_dotenv()
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

def ask_agent(question: str, history: list[dict] | None = None) -> tuple[str, list[str]]:
    api_key = os.getenv("OPENROUTER_API_KEY", "").strip()
    model = os.getenv("OPENROUTER_MODEL", "openrouter/free").strip()
    if not api_key:
        return "Configure OPENROUTER_API_KEY no arquivo .env antes de usar o chat.", []

    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    messages = [{"role": "system", "content": "Responda em português. Nunca calcule ou invente números; use as ferramentas."}]
    if history:
        messages.extend(history)
    messages.append({"role": "user", "content": question})

    resp = requests.post(OPENROUTER_URL, headers=headers, json={"model": model, "messages": messages, "tools": TOOLS_SCHEMA, "tool_choice": "auto"}, timeout=60)
    resp.raise_for_status()
    choice = resp.json()["choices"][0]["message"]
    tool_calls = choice.get("tool_calls") or []
    called_tools = []

    if tool_calls:
        messages.append(choice)
        for call in tool_calls:
            fn_name = call["function"]["name"]
            raw_args = call["function"].get("arguments") or "{}"
            args = json.loads(raw_args) if isinstance(raw_args, str) else raw_args
            called_tools.append(fn_name)
            fn = TOOL_REGISTRY.get(fn_name)
            result = fn(**args) if fn else {"erro": f"Ferramenta '{fn_name}' não encontrada."}
            messages.append({"role": "tool", "tool_call_id": call["id"], "content": json.dumps(result, ensure_ascii=False)})
        second = requests.post(OPENROUTER_URL, headers=headers, json={"model": model, "messages": messages}, timeout=60)
        second.raise_for_status()
        return second.json()["choices"][0]["message"]["content"], called_tools

    return choice.get("content", "Sem resposta do modelo."), called_tools
