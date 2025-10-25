import csv

DATA_FILE = 'app/data/bookings.csv'

def get_bookings():
    bookings = []
    with open(DATA_FILE, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            bookings.append(row)
    return bookings

def add_booking(customer_id, room_number, checkin_date, checkout_date):
    with open(DATA_FILE, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([customer_id, room_number, checkin_date, checkout_date])

def update_booking(booking_id, customer_id, room_number, checkin_date, checkout_date):
    bookings = get_bookings()
    bookings[int(booking_id)] = {'Customer ID': customer_id, 'Room Number': room_number, 'Check-in Date': checkin_date, 'Check-out Date': checkout_date}
    
    with open(DATA_FILE, 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=['Customer ID', 'Room Number', 'Check-in Date', 'Check-out Date'])
        writer.writeheader()
        writer.writerows(bookings)

def delete_booking(booking_id):
    bookings = get_bookings()
    del bookings[int(booking_id)]
    
    with open(DATA_FILE, 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=['Customer ID', 'Room Number', 'Check-in Date', 'Check-out Date'])
        writer.writeheader()
        writer.writerows(bookings)