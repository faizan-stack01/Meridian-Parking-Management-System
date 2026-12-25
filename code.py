from connection import db,cursor 
import matplotlib.pyplot as plt

# Register function 

def register_vehicle():

    print("\n  VEHICLE REGISTRATION ")

    owner_name = input("Enter Owner Name: ")
    vehicle_number = input("Enter Vehicle Number: ").strip().upper()
    vehicle_type = input("Enter Vehicle Type (Car/Bike/Van): ").strip().capitalize()
    phone = input("Enter Phone Number: ")

    query = """
    INSERT INTO Vehicles
    (owner_name, vehicle_number, vehicle_type, phone)
    VALUES (%s, %s, %s, %s)
    """

    values = (owner_name, vehicle_number, vehicle_type, phone)

    try:
        cursor.execute(query, values)
        db.commit()

        print("\nVehicle Registered Successfully!")

    except Exception as e:
        db.rollback()
        print("Error:", e)



# Check Available Slots

def check_available_slots():

    print("\n===== AVAILABLE PARKING SLOTS =====")

    query = """
    SELECT slot_id, slot_number, slot_type
    FROM Parking_Slots
    WHERE status = 'Available'
    """

    cursor.execute(query)
    slots = cursor.fetchall()

    if slots:
        print("\nID\tSlot Number\tVehicle Type")
        print("------------------------------------")

        for slot in slots:
            print(f"{slot[0]}\t{slot[1]}\t\t{slot[2]}")

        print("\nTotal Available Slots:", len(slots))

    else:
        print("\nSorry! No Parking Slots Available.")




#  Assign Parking Slot Function 


def assign_parking_slot():

    print("\n===== ASSIGN PARKING SLOT =====")

    vehicle_number = input("Enter Vehicle Number: ").strip().upper()

    # Check vehicle in database
    cursor.execute(
        "SELECT vehicle_id, vehicle_type FROM Vehicles WHERE vehicle_number = %s",
        (vehicle_number,)
    )

    vehicle = cursor.fetchone()

    if not vehicle:
        print("\nVehicle Not Registered!")
        return


    vehicle_id = vehicle[0]
    vehicle_type = vehicle[1]

    # Check if vehicle is already parked
    cursor.execute(
        "SELECT record_id FROM Parking_Records WHERE vehicle_id = %s AND exit_time IS NULL",
        (vehicle_id,)
    )

    if cursor.fetchone():
        print("\nThis Vehicle Is Already Parked!")
        return

    # Find suitable available slot
    cursor.execute(
        """
        SELECT slot_id, slot_number
        FROM Parking_Slots
        WHERE status = 'Available' AND slot_type = %s
        LIMIT 1
        """,
        (vehicle_type,)
    )

    slot = cursor.fetchone()

    if not slot:
        print("\nNo Suitable Parking Slot Available!")
        return

    slot_id = slot[0]
    slot_number = slot[1]

    try:
        # Create parking record
        cursor.execute(
            """
            INSERT INTO Parking_Records
            (vehicle_id, slot_id, entry_time)
            VALUES (%s, %s, NOW())
            """,
            (vehicle_id, slot_id)
        )

        # Update slot status
        cursor.execute(
            """
            UPDATE Parking_Slots
            SET status = 'Occupied'
            WHERE slot_id = %s
            """,
            (slot_id,)
        )

        db.commit()

        print("\nParking Slot Assigned Successfully!")
        print("Vehicle Number:", vehicle_number)
        print("Assigned Slot:", slot_number)

    except Exception as e:
        db.rollback()
        print("\nError:", e)



# vehicle_departure function

def vehicle_departure():

    print("\n===== VEHICLE DEPARTURE =====")

    vehicle_number = input("Enter Vehicle Number: ").upper()

    # Find active parking record
    query = """
    SELECT Parking_Records.record_id,
           Parking_Records.slot_id,
           Vehicles.vehicle_number,
           Parking_Slots.slot_number
    FROM Parking_Records
    INNER JOIN Vehicles
    ON Parking_Records.vehicle_id = Vehicles.vehicle_id
    INNER JOIN Parking_Slots
    ON Parking_Records.slot_id = Parking_Slots.slot_id
    WHERE Vehicles.vehicle_number = %s
    AND Parking_Records.exit_time IS NULL
    """

    cursor.execute(query, (vehicle_number,))
    record = cursor.fetchone()

    if not record:
        print("\nVehicle Is Not Currently Parked!")
        return

    record_id = record[0]
    slot_id = record[1]
    slot_number = record[3]

    print("\nVehicle Found!")
    print("Vehicle Number:", vehicle_number)
    print("Parking Slot:", slot_number)

    # Manually enter parking hours
    parking_hours = float(input("\nEnter Parking Hours: "))

    if parking_hours <= 0:
        print("Invalid Parking Hours!")
        return

    rate_per_hour = 50

    total_charges = parking_hours * rate_per_hour

    print("\n===== PARKING BILL =====")
    print("Parking Hours:", parking_hours)
    print("Rate Per Hour: Rs.", rate_per_hour)
    print("Total Charges: Rs.", total_charges)

    try:
        # Update parking record
        cursor.execute(
            """
            UPDATE Parking_Records
            SET exit_time = NOW(),
                parking_hours = %s,
                parking_charge = %s
            WHERE record_id = %s
            """,
            (parking_hours, total_charges, record_id)
        )

        # Make slot available again
        cursor.execute(
            """
            UPDATE Parking_Slots
            SET status = 'Available'
            WHERE slot_id = %s
            """,
            (slot_id,)
        )

        db.commit()

        print("\nVehicle Departure Successful!")
        print("Parking Slot", slot_number, "is now Available.")

    except Exception as e:
        db.rollback()
        print("\nError:", e)






# view_parking_records function


def view_parking_records():

    print("\n===== PARKING RECORDS =====")

    query = """
    SELECT
        Vehicles.vehicle_number,
        Vehicles.owner_name,
        Parking_Slots.slot_number,
        Parking_Records.entry_time,
        Parking_Records.exit_time,
        Parking_Records.parking_hours,
        Parking_Records.parking_charge
    FROM Parking_Records
    INNER JOIN Vehicles
    ON Parking_Records.vehicle_id = Vehicles.vehicle_id
    INNER JOIN Parking_Slots
    ON Parking_Records.slot_id = Parking_Slots.slot_id
    ORDER BY Parking_Records.record_id DESC
    """

    cursor.execute(query)
    records = cursor.fetchall()

    if records:
        for record in records:
            print("\n------------------------------")
            print("Vehicle Number:", record[0])
            print("Owner Name:", record[1])
            print("Parking Slot:", record[2])
            print("Entry Time:", record[3])
            print("Exit Time:", record[4])
            print("Parking Hours:", record[5])
            print("Parking Charges: Rs.", record[6])

            if record[4] is None:
                print("Status: Currently Parked")
            else:
                print("Status: Completed")
    else:
        print("\nNo Parking Records Found!")


# Ai Chart

def show_vehicle_chart():

    query = """
    SELECT Vehicles.vehicle_type, COUNT(*)
    FROM Parking_Records
    INNER JOIN Vehicles
    ON Parking_Records.vehicle_id = Vehicles.vehicle_id
    WHERE Parking_Records.exit_time IS NULL
    GROUP BY Vehicles.vehicle_type
    """

    cursor.execute(query)
    records = cursor.fetchall()

    vehicle_counts = {
        "Car": 0,
        "Bike": 0,
        "Van": 0
    }

    for record in records:
        vehicle_counts[record[0]] = record[1]

    vehicle_types = ["Cars", "Motorcycles", "Vans"]

    counts = [
        vehicle_counts["Car"],
        vehicle_counts["Bike"],
        vehicle_counts["Van"]
    ]

    plt.bar(vehicle_types, counts)

    plt.title("Currently Parked Vehicles by Type")
    plt.xlabel("Vehicle Types")
    plt.ylabel("Number of Vehicles")

    plt.show()


# MAIN MENU function


def main_menu():

    choice = ""

    while choice != "6":

        print("\n===== MERIDIAN PARKING MANAGEMENT =====")
        print("1. Register Vehicle")
        print("2. Check Available Slots")
        print("3. Assign Parking Slot")
        print("4. Vehicle Departure")
        print("5. View Parking Records")
        print("6. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":
            register_vehicle()

        elif choice == "2":
            check_available_slots()

        elif choice == "3":
            assign_parking_slot()

        elif choice == "4":
            vehicle_departure()

        elif choice == "5":
            view_parking_records()

        elif choice == "6":
            print("Thank You for Using Meridian Parking!")

        else:
            print("Invalid Choice!")

main_menu() 
show_vehicle_chart()
