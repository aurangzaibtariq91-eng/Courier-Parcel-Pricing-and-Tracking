
class ParcelReports:

    @staticmethod
    def show_parcels(parcels):

        # List comprehension
        names = [parcel.sender for parcel in parcels]

        print("All Senders:", names)

        # Lambda and filter
        heavy_parcels = list(
            filter(lambda p: p.weight >= 3, parcels)
        )

        print("\nHeavy Parcels (3 kg or more):")

        for parcel in heavy_parcels:
            print(parcel.parcel_id, parcel.weight, "kg")

        # Lambda and map
        parcel_ids = list(
            map(lambda p: p.parcel_id, parcels)
        )

        print("\nParcel IDs:", parcel_ids)
