from openai import AsyncOpenAI
from app.config import OPENAI_API_KEY, LINK_GRUPO, LINK_AULA
from app.prompts import build_system_prompt
from app.storage import get_lead, add_message

client = AsyncOpenAI(api_key=OPENAI_API_KEY)


async def gerar_resposta(subscriber_id: str, mensagem_usuario: str, etapa: str) -> dict:
    """Gera resposta da IA e retorna o texto + nova etapa pro ManyChat."""
    add_message(subscriber_id, "user", mensagem_usuario)

    lead = get_lead(subscriber_id)
    system_prompt = build_system_prompt(etapa)

    messages = [{"role": "system", "content": system_prompt}]
    for msg in lead["mensagens"]:
        messages.append({"role": msg["role"], "content": msg["content"]})

    response = await client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0.8,
        max_tokens=300,
    )

    resposta = response.choices[0].message.content
    nova_etapa = etapa

    if "[LINK_GRUPO]" in resposta:
        resposta = resposta.replace("[LINK_GRUPO]", LINK_GRUPO)
        nova_etapa = "pos_grupo"

    if "[LINK_AULA]" in resposta:
        resposta = resposta.replace("[LINK_AULA]", LINK_AULA)
        nova_etapa = "pos_aula"

    add_message(subscriber_id, "assistant", resposta)

    return {"resposta": resposta, "etapa": nova_etapa}
