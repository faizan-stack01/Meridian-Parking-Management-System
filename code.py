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
