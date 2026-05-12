import serial
import time
from Bot.Environment_State import set_sensor_data
from Services.Central_Intelligence_Service import central_intelligence

SERIAL_PORT = '/dev/ttyUSB0'
BAUD_RATE = 9600

def parse_sensor_data(data_string):
    try:
        parts = data_string.split('|')
        return {p.split(':')[0]: float(p.split(':')[1]) for p in parts}
    except:
        return None

def monitor_loop():
    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
        ser.flush()
        print("Friday Monitoring Service: Online")
        
        while True:
            if ser.in_waiting > 0:
                line = ser.readline().decode('utf-8', errors='ignore').strip()
                if not line: continue
                
                readings = parse_sensor_data(line)
                if readings:
                    set_sensor_data(readings)

                    if readings.get('TEMP', 0) > 28 or readings.get('AIR', 0) > 400:
                        central_intelligence(f"ALERT: Critical levels detected! {line}", source="SENSOR")
                        time.sleep(30) 
            
            time.sleep(0.1) 
    except Exception as e:
        print(f"Erro no Serial: {e}")
        time.sleep(5)