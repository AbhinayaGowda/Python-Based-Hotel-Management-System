import csv

DATA_FILE = 'app/data/rooms.csv'

def get_rooms():
    rooms = []
    with open(DATA_FILE, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            rooms.append(row)
    return rooms

def add_room(room_number, room_type, price, availability):
    with open(DATA_FILE, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([room_number, room_type, price, availability])

def update_room(room_id, room_number, room_type, price, availability):
    rooms = get_rooms()
    rooms[int(room_id)] = {'Room Number': room_number, 'Type': room_type, 'Price': price, 'Availability': availability}
    
    with open(DATA_FILE, 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=['Room Number', 'Type', 'Price', 'Availability'])
        writer.writeheader()
        writer.writerows(rooms)

def delete_room(room_id):
    rooms = get_rooms()
    del rooms[int(room_id)]
    
    with open(DATA_FILE, 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=['Room Number', 'Type', 'Price', 'Availability'])
        writer.writeheader()
        writer.writerows(rooms)