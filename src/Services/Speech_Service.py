import subprocess
import shlex

def friday_say(text, coral_ip="192.168.1.8"):
    """Envia texto para a Friday de forma segura, sem quebrar o terminal."""
    if not text:
        return

    clean_text = text.split("[CMD:")[0].strip()
    

    safe_text = shlex.quote(clean_text)

    piper_cmd = (
        f"/home/mendel/piper/piper --model /home/mendel/Friday/en_US-amy-medium.onnx "
        f"--output_raw | aplay -r 22050 -f S16_LE -t raw"
    )
    
    full_command = f"ssh mendel@{coral_ip} {shlex.quote(f'echo {safe_text} | {piper_cmd}')}"

    try:
       
        subprocess.Popen(full_command, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception as e:
        print(f"Erro ao enviar áudio: {e}")