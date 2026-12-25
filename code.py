from connection import db,cursor 


# Register function 

def register_vehicle():

    print("\n  VEHICLE REGISTRATION ")

    owner_name = input("Enter Owner Name: ")
    vehicle_number = input("Enter Vehicle Number: ").upper()
    vehicle_type = input("Enter Vehicle Type (Car/Bike/Van): ")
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

    vehicle_number = input("Enter Vehicle Number: ").upper()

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



