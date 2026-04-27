import websockets
import asyncio, json
import random
import time

data = {
    "device_id": "fitbit_sense2_A3F2B1",
    "timestamp": "2026-04-27T14:32:05Z",
    "heart_rate": {
        "bpm": 72,
        "confidence": 3          # 0=indisponible, 1=faible, 2=moyen, 3=élevé
    },
    "eda": {
        "conductance_us": 0.043  # µSiemens — réponse électrodermale
    },
    "accelerometer": {
        "x": 0.12,               # en G (gravité)
        "y": -0.03,
        "z": 9.81
    },
    "spo2_percent": 97.4,        # mis à jour toutes les 30s, sinon dernière valeur
    "skin_temperature_delta": +0.3,  # variation vs baseline en °C
    "altitude_floors": 2,
    "steps_total": 3842,
    "gps": {
        "latitude": 6.1725,
        "longitude": 1.2314,
        "accuracy_m": 5.2
    },
    "battery_percent": 81
}

import random
from datetime import datetime, timezone

def generate_fitbit_data(base: dict) -> dict:
    """
    Génère des données Fitbit vraisemblables à partir d'une base,
    avec de petites variations aléatoires réalistes.
    """
    return {
        "device_id": base["device_id"],
        "timestamp": datetime.now(timezone.utc).isoformat(),

        "heart_rate": {
            
            "bpm": max(45, min(180, base["heart_rate"]["bpm"] + random.randint(-5, 5))),
          
            "confidence": random.choices([2, 3], weights=[1, 9])[0]
        },

        "eda": {
            
            "conductance_us": round(
                max(0.001, base["eda"]["conductance_us"] + random.uniform(-0.005, 0.01)), 4
            )
        },

        "accelerometer": {
      
            "x": round(base["accelerometer"]["x"] + random.uniform(-0.05, 0.05), 3),
            "y": round(base["accelerometer"]["y"] + random.uniform(-0.05, 0.05), 3),
            
            "z": round(base["accelerometer"]["z"] + random.uniform(-0.1, 0.1), 3),
        },

  
        "spo2_percent": round(
            max(95.0, min(100.0, base["spo2_percent"] + random.uniform(-0.3, 0.3))), 1
        ),

      
        "skin_temperature_delta": round(
            base["skin_temperature_delta"] + random.uniform(-0.1, 0.1), 2
        ),

        
        "altitude_floors": base["altitude_floors"] + random.choices(
            [0, 1], weights=[8, 2]
        )[0],

    
        "steps_total": base["steps_total"] + random.randint(0, 8),

        "gps": {
          
            "latitude":  round(base["gps"]["latitude"]  + random.uniform(-0.00001, 0.00001), 6),
            "longitude": round(base["gps"]["longitude"] + random.uniform(-0.00001, 0.00001), 6),
           
            "accuracy_m": round(random.uniform(3.0, 8.0), 1)
        },

     
        "battery_percent": max(1, base["battery_percent"] - random.choices(
            [0, 1], weights=[9, 1]
        )[0])
    }


base_data = {
    "device_id": "fitbit_sense2_A3F2B1",
    "heart_rate":   {"bpm": 72, "confidence": 3},
    "eda":          {"conductance_us": 0.043},
    "accelerometer":{"x": 0.12, "y": -0.03, "z": 9.81},
    "spo2_percent": 97.4,
    "skin_temperature_delta": 0.3,
    "altitude_floors": 2,
    "steps_total":  3842,
    "gps":          {"latitude": 6.1725, "longitude": 1.2314, "accuracy_m": 5.2},
    "battery_percent": 81
}



async def client():
    url = "ws://127.0.0.1:8081/ws"  

    async with websockets.connect(url) as websocket:
        while True:
            data = generate_fitbit_data(base_data)
            base_data.update(data)  # mise à jour de la base
            
            await websocket.send(json.dumps(data))
            print(f"Envoyé : {data['timestamp']}")
            
            await asyncio.sleep(5) 

asyncio.run(client())

