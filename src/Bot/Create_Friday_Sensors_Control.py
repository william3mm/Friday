from Prompts.SensorsModelPrompt import SYSTEM_PROMPT_SENSORS
def create_model_friday_sensors(client):
    response = client.chat.completions.create(
        model = "gpt-4o",
        messages = [
            {"role":"system", "content":SYSTEM_PROMPT_SENSORS},
            {"role":"user","content":"Friday, system check. Initialize environment monitoring."}
        ]
    )
    return response.choices[0].message.content