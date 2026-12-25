from connection import db,cursor 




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