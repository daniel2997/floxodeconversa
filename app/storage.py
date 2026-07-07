from datetime import datetime

leads: dict[str, dict] = {}


def get_lead(subscriber_id: str) -> dict:
    if subscriber_id not in leads:
        leads[subscriber_id] = {
            "mensagens": [],
            "criado_em": datetime.now().isoformat(),
        }
    return leads[subscriber_id]


def add_message(subscriber_id: str, role: str, content: str):
    lead = get_lead(subscriber_id)
    lead["mensagens"].append({"role": role, "content": content})
    # Manter apenas as ultimas 20 mensagens pra nao estourar memoria
    if len(lead["mensagens"]) > 20:
        lead["mensagens"] = lead["mensagens"][-20:]
