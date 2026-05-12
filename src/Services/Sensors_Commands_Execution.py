import os

def sensorsCommandExecution(response_text):
    """Procura por tags de comando na resposta da IA e executa via SSH."""
    
    commands = {
        "[CMD:ON]": "on",
        "[CMD:OFF]": "off",
        "[CMD:17]": "17",
        "[CMD:22]": "22",
        "[CMD:25]": "25"
    }

    for tag, arg in commands.items():
        if tag in response_text:
            print(f"Executing: {tag}")
            ssh_cmd = f'ssh mendel@192.168.1.8 "python3 /home/mendel/Friday/conexao_friday_arduino.py {arg}"'
            os.system(ssh_cmd)