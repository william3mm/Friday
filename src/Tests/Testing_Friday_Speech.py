import subprocess

def friday_say(text, coral_ip="192.168.1.8"):
    """Envia texto para ser sintetizado e reproduzido na Coral Dev Board."""
    
    command = (
        f"echo '{text}' | ssh mendel@{coral_ip} "
        f"'./piper/piper --model en_US-amy-medium.onnx --output_raw | "
        f"aplay -r 22050 -f S16_LE -t raw -'"
    )
    
    try:
        subprocess.run(command, shell=True, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Erro na comunicação com a Friday: {e}")

# Teste rápido
if __name__ == "__main__":
    friday_say("Hello there")