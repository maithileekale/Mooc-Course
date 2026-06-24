from sensor import get_sensor_data
from alert import check_alert

data = get_sensor_data()

print(data)

print(
    check_alert(
        data["garbage_level"]
    )
)