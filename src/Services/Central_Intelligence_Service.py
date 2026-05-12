from Bot.Create_Bot import create_model
from Prompts.SensorsModelPrompt import SYSTEM_PROMPT_SENSORS
from Services.Speech_Service import friday_say
from Services.Sensors_Commands_Execution import sensorsCommandExecution
from Bot.Environment_State import get_formatted_status
client = create_model()

def central_intelligence(user_text, source="USER"):
    current_environment = get_formatted_status()
    
    full_context = f"LAB_STATUS: {current_environment}\nUSER_INPUT: {user_text}"

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT_SENSORS},
        {"role": "user", "content": full_context}
    ]

    print(f"[{source}] Processing: {user_text}")

    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=messages
        )
        resposta_ia = response.choices[0].message.content
        print(f"Friday: {resposta_ia}")

        sensorsCommandExecution(resposta_ia)
        texto_limpo = resposta_ia.split("[CMD:")[0].strip()
        friday_say(texto_limpo)

    except Exception as e:
        print(f"Erro na inteligência central: {e}")