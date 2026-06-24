import random

def get_sensor_data():
    return {
        "garbage_level": random.randint(0, 100),
        "weight": round(random.uniform(1, 20), 2),
        "latitude": 16.7050,
        "longitude": 74.2433
    }