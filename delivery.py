
class Delivery:

    def __init__(self, parcel_id):
        self.parcel_id = parcel_id
        self.status = "Booked"

    def update_status(self, new_status):

        if new_status in ["Booked", "In Transit", "Delivered"]:
            self.status = new_status
            print("Status Updated Successfully!")

        else:
            print("Invalid Delivery Status!")

    def show_status(self):
        print("Parcel ID:", self.parcel_id)
        print("Current Status:", self.status)
