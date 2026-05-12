from Bot.Create_Bot import create_model # Sua função que carrega a API Key
from Prompts.SensorsModelPrompt import SYSTEM_PROMPT_SENSORS

def testar_friday():
    client = create_model()
    
    dados_normais = "TEMP:23.5|HUM:45|AIR:120"
    
    # Caso 2: Alerta de calor e qualidade do ar ruim (simulando fumo ou falta de ventilação)
    dados_alerta = "TEMP:31.2|HUM:65|AIR:550"

    print("--- Testando Resposta da Friday (Ambiente Normal) ---")
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT_SENSORS},
            {"role": "user", "content": f"Sensor Data: {dados_normais}. Status report, please."}
        ]
    )
    print(f"Friday diz: {response.choices[0].message.content}\n")

    print("--- Testando Resposta da Friday (Situação de Risco) ---")
    response_alerta = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT_SENSORS},
            {"role": "user", "content": f"Sensor Data: {dados_alerta}. Analyze and advise."}
        ]
    )
    print(f"Friday diz: {response_alerta.choices[0].message.content}")

if __name__ == "__main__":
    testar_friday()