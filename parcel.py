
class Parcel:

    total_parcels = 0

    def __init__(self, parcel_id, sender, receiver, weight):

        self.parcel_id = parcel_id
        self.sender = sender
        self.receiver = receiver
        self.weight = weight

        Parcel.total_parcels += 1

    # Encapsulation: Weight protected through property
    @property
    def weight(self):
        return self.__weight

    @weight.setter
    def weight(self, value):

        if value <= 0:
            raise ValueError("Weight must be greater than zero!")

        self.__weight = value

    # Optional argument
    def get_details(self, show_weight=True):

        details = f"Parcel ID: {self.parcel_id}\n"
        details += f"Sender: {self.sender}\n"
        details += f"Receiver: {self.receiver}\n"

        if show_weight:
            details += f"Weight: {self.weight} kg"

        return details

    # Operator overloading
    def __lt__(self, other):
        return self.weight < other.weight

    def __str__(self):
        return self.get_details()
