
import serial
import sys
import time

# Confira se o Arduino est   em /dev/ttyACM0 ou /dev/ttyACM1
porta = '/dev/ttyACM0' 

def enviar(comando):
    try:
        with serial.Serial(porta, 115200, timeout=1) as arduino:
            print(f"A ligar ao Arduino em {porta}...")
            time.sleep(2) 
            arduino.write((comando + '\n').encode())
            print(f"Comando '{comando}' enviado com sucesso!")
            linha = arduino.readLine().encode('utf-8').strip()
            if linha:
               print(f"Resposta do Arduino: {linha}")
    except Exception as e:
        print(f"Erro Serial: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        mapa_comandos = {
            "on":"AC_ON",
            "off":"AC_OFF",
            "17":"SET_17",
            "22":"SET_22",
            "25":"SET_25"
        }
        arg = sys.argv[1].lower()
        if arg in mapa_comandos:
            enviar(mapa_comandos[arg])
        else:
            print("Comando inválido. Use: on, off, 17,22,25")
