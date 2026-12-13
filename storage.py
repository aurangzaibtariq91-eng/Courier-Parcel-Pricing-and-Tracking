
import csv
import os


class Storage:

    FILE_NAME = "data/parcels.csv"

    HEADERS = [
        "Parcel ID",
        "Sender",
        "Receiver",
        "Weight",
        "Price",
        "Status"
    ]

    @staticmethod
    def prepare_file():

        folder = os.path.dirname(Storage.FILE_NAME)

        if folder:
            os.makedirs(folder, exist_ok=True)

        if not os.path.exists(Storage.FILE_NAME):
            with open(Storage.FILE_NAME, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(Storage.HEADERS)
            return

        # Existing CSV ko naye format mein convert karna
        with open(Storage.FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            records = list(reader)

        with open(Storage.FILE_NAME, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=Storage.HEADERS)
            writer.writeheader()

            for record in records:
                writer.writerow({
                    "Parcel ID": record.get("Parcel ID", ""),
                    "Sender": record.get("Sender", ""),
                    "Receiver": record.get("Receiver", ""),
                    "Weight": record.get("Weight", ""),
                    "Price": record.get("Price", ""),
                    "Status": record.get("Status", "Booked")
                })

    @staticmethod
    def save_parcel(parcel, price, status="Booked"):

        try:
            Storage.prepare_file()

            with open(Storage.FILE_NAME, "a", newline="") as file:
                writer = csv.writer(file)

                writer.writerow([
                    parcel.parcel_id,
                    parcel.sender,
                    parcel.receiver,
                    parcel.weight,
                    price,
                    status
                ])

            print("Parcel saved successfully!")
            return True

        except OSError as error:
            print("File Error:", error)
            return False

    @staticmethod
    def load_parcels():

        try:
            Storage.prepare_file()

            with open(Storage.FILE_NAME, "r", newline="") as file:
                reader = csv.DictReader(file)
                return list(reader)

        except OSError as error:
            print("File Error:", error)
            return []

    @staticmethod
    def update_status(parcel_id, new_status):

        allowed_statuses = [
            "Booked",
            "In Transit",
            "Delivered"
        ]

        if new_status not in allowed_statuses:
            return False

        try:
            records = Storage.load_parcels()

            found = False

            for record in records:
                if record["Parcel ID"] == parcel_id:
                    record["Status"] = new_status
                    found = True

            if not found:
                return False

            with open(Storage.FILE_NAME, "w", newline="") as file:
                writer = csv.DictWriter(
                    file,
                    fieldnames=Storage.HEADERS
                )

                writer.writeheader()
                writer.writerows(records)

            return True

        except OSError as error:
            print("File Error:", error)
            return False
