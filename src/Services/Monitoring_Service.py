import serial
import time
from Bot.Create_Bot import create_model
from Prompts.SensorsModelPrompt import SYSTEM_PROMPT_SENSORS
from Services.Speech_Service import friday_say
SERIAL_PORT = '/dev/ttyUSB0'
BAUD_RATE = 9600

def parse_sensor_data(data_string):
    try:
        parts = data_string.split('|')
        readings = {p.split(':')[0]: float(p.split(':')[1]) for p in parts}
        return readings
    except:
        return None

def monitor_loop():
    client = create_model()
    ser = serial.Serial(SERIAL_PORT,BAUD_RATE,timeout=1)
    ser.flush()
    print("Friday Monitoring Service: Online")
    
    while True:
        try:
            if ser.in_waiting > 0:
                line = ser.readline().decode('utf-8', errors='ignore').strip()
                if not line: continue
                
                readings = parse_sensor_data(line)

                if readings:
                    if readings['TEMP'] > 28 or readings['TEMP'] < 18 or readings['AIR'] > 400:
                        print(f"!!! Threshold exceeded: {line}. Consulting Friday...")

                        response = client.chat.completions.create(
                            model="gpt-4o",
                            messages=[
                               {"role": "system", "content": SYSTEM_PROMPT_SENSORS},
                               {"role": "user", "content": f"ALERT: Current readings are {line}. Advise immediately."}
                            ]
                        )
                        
                        advice = response.choices[0].message.content
                        print(f"Friday: {advice}")
                        
                        friday_say(advice)
                        
                        time.sleep(30) 
            
            time.sleep(0.1) 
            
        except KeyboardInterrupt:
            print("Shutting down Friday Monitoring...")
            ser.close()
            break
        except Exception as e:
            print(f"Erro no loop: {e}")
            time.sleep(5)

            


if __name__ == "__main__":
    monitor_loop()