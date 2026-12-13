
import tkinter as tk
from tkinter import messagebox, ttk

from parcel import Parcel
from delivery_types import StandardDelivery, ExpressDelivery
from storage import Storage


# Generate unique Parcel ID
def generate_parcel_id():

    records = Storage.load_parcels()

    numbers = []

    for record in records:
        parcel_id = record["Parcel ID"]

        if parcel_id.startswith("P"):
            try:
                numbers.append(int(parcel_id[1:]))
            except ValueError:
                continue

    next_number = max(numbers, default=100) + 1

    return f"P{next_number}"


# Calculate delivery price
def calculate():

    try:
        weight = float(weight_entry.get())

        if weight <= 0:
            raise ValueError("Weight must be greater than zero!")

        standard = StandardDelivery(weight)
        express = ExpressDelivery(weight)

        result_label.config(
            text=f"Standard: Rs. {standard.calculate_charges()}\n"
                 f"Express: Rs. {express.calculate_charges()}"
        )

    except ValueError as error:
        messagebox.showerror("Input Error", str(error))


# Save parcel
def save_parcel():

    try:
        sender = sender_entry.get().strip()
        receiver = receiver_entry.get().strip()
        weight = float(weight_entry.get())

        if not sender or not receiver:
            raise ValueError("Enter sender and receiver names!")

        if weight <= 0:
            raise ValueError("Weight must be greater than zero!")

        delivery_type = delivery_var.get()

        if delivery_type == "Standard":
            price = StandardDelivery(weight).calculate_charges()
        else:
            price = ExpressDelivery(weight).calculate_charges()

        parcel_id = generate_parcel_id()

        parcel = Parcel(parcel_id, sender, receiver, weight)

        success = Storage.save_parcel(
            parcel,
            price,
            "Booked"
        )

        if success:
            messagebox.showinfo(
                "Success",
                f"Parcel saved successfully!\nParcel ID: {parcel_id}"
            )

            parcel_id_entry.delete(0, tk.END)
            sender_entry.delete(0, tk.END)
            receiver_entry.delete(0, tk.END)
            weight_entry.delete(0, tk.END)

            view_parcels()

    except ValueError as error:
        messagebox.showerror("Input Error", str(error))


# View saved parcels
def view_parcels():

    for item in parcel_table.get_children():
        parcel_table.delete(item)

    records = Storage.load_parcels()

    for record in records:
        parcel_table.insert(
            "",
            tk.END,
            values=(
                record["Parcel ID"],
                record["Sender"],
                record["Receiver"],
                record["Weight"],
                record["Price"],
                record["Status"]
            )
        )


# Track a parcel
def track_parcel():

    parcel_id = tracking_entry.get().strip()

    if not parcel_id:
        messagebox.showerror(
            "Error",
            "Please enter Parcel ID!"
        )
        return

    records = Storage.load_parcels()

    for record in records:

        if record["Parcel ID"] == parcel_id:

            messagebox.showinfo(
                "Parcel Tracking",
                f"Parcel ID: {record['Parcel ID']}\n"
                f"Sender: {record['Sender']}\n"
                f"Receiver: {record['Receiver']}\n"
                f"Weight: {record['Weight']} kg\n"
                f"Price: Rs. {record['Price']}\n"
                f"Status: {record['Status']}"
            )
            return

    messagebox.showerror("Not Found", "Parcel not found!")


# Update delivery status
def update_status():

    parcel_id = tracking_entry.get().strip()
    new_status = status_var.get()

    if not parcel_id:
        messagebox.showerror("Error", "Enter Parcel ID first!")
        return

    success = Storage.update_status(parcel_id, new_status)

    if success:
        messagebox.showinfo(
            "Success",
            "Delivery status updated successfully!"
        )
        view_parcels()
    else:
        messagebox.showerror(
            "Error",
            "Parcel not found or status could not be updated!"
        )


# Main window
root = tk.Tk()
root.title("Courier Management System")
root.geometry("850x750")

heading = tk.Label(
    root,
    text="COURIER MANAGEMENT SYSTEM",
    font=("Arial", 18, "bold")
)
heading.pack(pady=15)


# Booking section
booking_frame = tk.LabelFrame(
    root,
    text="Parcel Booking",
    padx=15,
    pady=10
)
booking_frame.pack(fill="x", padx=20, pady=5)

tk.Label(booking_frame, text="Sender Name").grid(row=0, column=0)
sender_entry = tk.Entry(booking_frame)
sender_entry.grid(row=0, column=1, padx=10, pady=5)

tk.Label(booking_frame, text="Receiver Name").grid(row=1, column=0)
receiver_entry = tk.Entry(booking_frame)
receiver_entry.grid(row=1, column=1, padx=10, pady=5)

tk.Label(booking_frame, text="Weight (kg)").grid(row=2, column=0)
weight_entry = tk.Entry(booking_frame)
weight_entry.grid(row=2, column=1, padx=10, pady=5)

tk.Label(booking_frame, text="Delivery Type").grid(row=3, column=0)

delivery_var = tk.StringVar(value="Standard")

delivery_menu = ttk.Combobox(
    booking_frame,
    textvariable=delivery_var,
    values=["Standard", "Express"],
    state="readonly"
)
delivery_menu.grid(row=3, column=1, padx=10, pady=5)

tk.Button(
    booking_frame,
    text="Calculate Price",
    command=calculate
).grid(row=4, column=0, pady=10)

tk.Button(
    booking_frame,
    text="Save Parcel",
    command=save_parcel
).grid(row=4, column=1, pady=10)

result_label = tk.Label(
    booking_frame,
    text="",
    font=("Arial", 11)
)
result_label.grid(row=5, column=0, columnspan=2)


# Tracking section
tracking_frame = tk.LabelFrame(
    root,
    text="Parcel Tracking and Status",
    padx=15,
    pady=10
)
tracking_frame.pack(fill="x", padx=20, pady=10)

tk.Label(
    tracking_frame,
    text="Parcel ID"
).grid(row=0, column=0)

tracking_entry = tk.Entry(tracking_frame)
tracking_entry.grid(row=0, column=1, padx=10)

tk.Button(
    tracking_frame,
    text="Track Parcel",
    command=track_parcel
).grid(row=0, column=2, padx=5)

tk.Label(
    tracking_frame,
    text="New Status"
).grid(row=1, column=0, pady=10)

status_var = tk.StringVar(value="In Transit")

status_menu = ttk.Combobox(
    tracking_frame,
    textvariable=status_var,
    values=["Booked", "In Transit", "Delivered"],
    state="readonly"
)
status_menu.grid(row=1, column=1, padx=10)

tk.Button(
    tracking_frame,
    text="Update Status",
    command=update_status
).grid(row=1, column=2, padx=5)


# Saved parcels section
table_frame = tk.LabelFrame(
    root,
    text="Saved Parcel Records",
    padx=10,
    pady=10
)
table_frame.pack(fill="both", expand=True, padx=20, pady=10)

columns = (
    "Parcel ID",
    "Sender",
    "Receiver",
    "Weight",
    "Price",
    "Status"
)

parcel_table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)

for column in columns:
    parcel_table.heading(column, text=column)
    parcel_table.column(column, width=115)

parcel_table.pack(fill="both", expand=True)

tk.Button(
    root,
    text="Refresh Records",
    command=view_parcels
).pack(pady=5)


# Load existing records when GUI starts
view_parcels()

root.mainloop()
