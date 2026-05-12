import time
_current_readings = {
    "TEMP": 0.0,
    "HUM": 0.0,
    "AIR": 0.0,
    "LAST_UPDATE": 0
}

def set_sensor_data(readings):
    """Atualiza o estado global com novos dados do Arduino."""
    global _current_readings
    if readings:
        _current_readings.update(readings)
        _current_readings["LAST_UPDATE"] = time.time()

def get_sensor_data():
    """Retorna o estado atual dos sensores para a Friday consultar."""
    return _current_readings

def get_formatted_status():
    """Retorna uma string pronta para ser injetada no prompt da IA."""
    data = _current_readings
    return f"Temperature: {data['TEMP']}°C, Humidity: {data['HUM']}%, Air Quality: {data['AIR']}."