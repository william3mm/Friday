import speech_recognition as sr
from Services.Central_Intelligence_Service import central_intelligence

r = sr.Recognizer()
r.energy_threshold = 1000
r.dynamic_energy_threshold = False

def hearing():
    """Loop contínuo que ouve o microfone e envia para o Core."""
    while True:
        with sr.Microphone(device_index=0) as source:
            print("\n" + "-"*20)
            print("Listening...")
            

            r.adjust_for_ambient_noise(source, duration=0.5)

            try:
                audio = r.listen(source, timeout=10, phrase_time_limit=4)
                print("Processing...")
                
                texto = r.recognize_google(audio, language='en-US').lower()
                print(f">>> YOU: '{texto}'")

                central_intelligence(user_text=texto, source="USER")

            except sr.UnknownValueError:
                pass
            except sr.WaitTimeoutError:
                pass
            except Exception as e:
                print(f"Erro no serviço de audição: {e}")