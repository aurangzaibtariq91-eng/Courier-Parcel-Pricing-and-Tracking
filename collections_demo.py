
class ParcelCollections:

    @staticmethod
    def show_collections(parcels):

        # List
        parcel_names = [p.sender for p in parcels]

        # Tuple
        parcel_info = (parcels[0].parcel_id, parcels[0].weight)

        # Set
        unique_senders = {p.sender for p in parcels}

        # Dictionary
        parcel_dictionary = {
            p.parcel_id: {
                "sender": p.sender,
                "receiver": p.receiver,
                "weight": p.weight
            }
            for p in parcels
        }

        print("List:", parcel_names)
        print("Tuple:", parcel_info)
        print("Unique Senders:", unique_senders)
        print("Dictionary:", parcel_dictionary)
