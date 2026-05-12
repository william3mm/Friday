import threading
from Services.Hearing_Service import hearing
from Services.Monitoring_Service import monitor_loop

def main():
    print("Initializing Friday OS...")

    thread_voz = threading.Thread(target=hearing)
    
    thread_sensores = threading.Thread(target=monitor_loop)

    thread_voz.start()
    thread_sensores.start()

if __name__ == "__main__":
    main()