
class ParcelZipDemo:

    @staticmethod
    def show_parcel_summary(parcels):

        parcel_ids = [p.parcel_id for p in parcels]
        senders = [p.sender for p in parcels]
        receivers = [p.receiver for p in parcels]

        print("\n===== ZIP FUNCTION DEMO =====")

        for parcel_id, sender, receiver in zip(
            parcel_ids, senders, receivers
        ):
            print(f"Parcel ID: {parcel_id}")
            print(f"Sender: {sender}")
            print(f"Receiver: {receiver}")
            print("--------------------")
