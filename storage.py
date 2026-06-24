import csv
import os

def save_data(data):

    file_exists = os.path.isfile("data.csv")

    with open("data.csv", "a", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=data.keys()
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow(data)