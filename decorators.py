
import csv
import os


class Storage:

    FILE_NAME = "data/parcels.csv"

    @staticmethod
    def save_parcel(parcel, price):

        file_exists = os.path.exists(Storage.FILE_NAME)

        try:
            with open(Storage.FILE_NAME, "a", newline="") as file:

                writer = csv.writer(file)

                if not file_exists:
                    writer.writerow([
                        "Parcel ID",
                        "Sender",
                        "Receiver",
                        "Weight",
                        "Price"
                    ])

                writer.writerow([
                    parcel.parcel_id,
                    parcel.sender,
                    parcel.receiver,
                    parcel.weight,
                    price
                ])

            print("Parcel saved successfully!")

        except OSError as error:
            print("File Error:", error)

    @staticmethod
    def load_parcels():

        try:
            with open(Storage.FILE_NAME, "r", newline="") as file:

                reader = csv.reader(file)

                for row in reader:
                    print(row)

        except FileNotFoundError:
            print("CSV file not found!")
        except OSError as error:
            print("File Error:", error)
