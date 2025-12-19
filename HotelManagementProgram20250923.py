
# Hotel management Program

# Enter Number of Guests: 2
# Guest-2 Name:
# Guest-2 Aadhar Number:
# Guest-2 Age:
# Guest-2 Room Type: (Single, Double, Suite, Duplex)


dictGuestDetails = {
                    'Guest-1': {'GuestName':'Priya Patil','Aadhar Num': 838388, 'GuestAge': 23, 'RoomType':'Single','Guest Category' : 'Silver'},
                    'Guest-2': {'GuestName':'Priti Patil','Aadhar Num': 6767, 'GuestAge': 20, 'RoomType':'Double'}
                    }

# Room Type --> Single
# Guest Category = Silver
#
# Room Type --> Double
# Guest Category = Golden
#
# Room Type --> duplex, Suite
# Guest Category = Platinum




# Hotel Management Program

# Guest Category based on Room Type
def get_guest_category(room_type):
    if room_type.lower() == "single":
        return "Silver"
    elif room_type.lower() == "double":
        return "Golden"
    elif room_type.lower() in ["suite", "duplex"]:
        return "Platinum"
    else:
        return "Unknown"

dictGuestDetails = {}
num_guests = int(input("Enter Number of Guests: "))

for i in range(1, num_guests + 1):
    print(f"\nEnter details for Guest-{i}:")
    name = input("Guest Name: ")
    aadhar = input("Aadhar Number: ")
    age = int(input("Age: "))
    room_type = input("Room Type (Single, Double, Suite, Duplex): ")

    category = get_guest_category(room_type)

    dictGuestDetails[f"Guest-{i}"] = {
        "GuestName": name,
        "Aadhar Num": aadhar,
        "GuestAge": age,
        "RoomType": room_type,
        "Guest Category": category
    }

# Display Guest Details
print("\n--- Guest Details ---")
for guest, details in dictGuestDetails.items():
    print(f"{guest}: {details}")



















