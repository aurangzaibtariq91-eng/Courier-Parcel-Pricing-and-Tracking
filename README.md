# Courier Parcel Pricing and Delivery Status Tracking

A Python-based Courier Management System developed using Object-Oriented Programming (OOP).

## Project Description

This application allows users to book courier parcels, calculate delivery charges, track parcels, and update delivery status through a graphical user interface.

## Features

- Book a new parcel.
- Calculate Standard and Express delivery charges.
- Generate a unique Parcel ID.
- Track parcels using Parcel ID.
- Update delivery status.
- View saved parcel records.
- Save and load parcel data using CSV files.
- Graphical User Interface using Tkinter.

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- Tkinter
- CSV File Handling
- Git and GitHub

## Pricing Rules

- Standard Delivery: Rs. 150 + Rs. 50 per kg.
- Express Delivery: Rs. 250 + Rs. 50 per kg.

## Project Structure

```text
courier_parcel_project/
│
├── main.py
├── parcel.py
├── pricing.py
├── delivery.py
├── delivery_types.py
├── tracking_mixin.py
├── audit_mixin.py
├── decorators.py
├── storage.py
├── gui.py
├── reports.py
├── collections_demo.py
├── zip_demo.py
├── flexible_args.py
├── data/
│   └── parcels.csv
└── README.md
```

## How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run this command:

```bash
python main.py
```

## Data Storage

Parcel records are stored in `data/parcels.csv` using CSV file handling.

## Developer

Developed as an Object-Oriented Programming term project.