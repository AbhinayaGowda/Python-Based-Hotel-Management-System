from flask import Blueprint, render_template, request, redirect, url_for
from . import customer, room, booking, billing

bp = Blueprint('main', __name__)

from flask import Blueprint, render_template, request, redirect, url_for
from . import customer, room, booking, billing
from datetime import datetime

bp = Blueprint('main', __name__)

def calculate_total_revenue():
    total_revenue = 0
    bookings = booking.get_bookings()
    rooms = room.get_rooms()
    for b in bookings:
        checkin_date = datetime.strptime(b['Check-in Date'], '%Y-%m-%d')
        checkout_date = datetime.strptime(b['Check-out Date'], '%Y-%m-%d')
        number_of_nights = (checkout_date - checkin_date).days
        room_number = b['Room Number']
        room_price = 0
        for r in rooms:
            if r['Room Number'] == room_number:
                room_price = int(r['Price'])
                break
        total_revenue += room_price * number_of_nights
    return total_revenue

@bp.route('/')
def index():
    customers_count = len(customer.get_customers())
    rooms_data = room.get_rooms()
    available_rooms = len([r for r in rooms_data if r['Availability'].lower() == 'available'])
    booked_rooms = len(rooms_data) - available_rooms
    total_revenue = calculate_total_revenue()
    recent_bookings = booking.get_bookings()[-5:]
    customers_data = customer.get_customers()

    return render_template('index.html',
                    customers_count=customers_count,
                    available_rooms=available_rooms,
                    booked_rooms=booked_rooms,
                    total_revenue=total_revenue,
                    recent_bookings=recent_bookings,
                    customers=customers_data)

@bp.route('/customers', methods=['GET', 'POST'])
def customers():
    if request.method == 'POST':
        name = request.form['name']
        contact = request.form['contact']
        id_proof = request.form['id_proof']
        customer.add_customer(name, contact, id_proof)
        return redirect(url_for('main.customers'))
    
    customers = customer.get_customers()
    return render_template('customers.html', customers=customers)

@bp.route('/edit_customer/<int:customer_id>', methods=['GET', 'POST'])
def edit_customer(customer_id):
    if request.method == 'POST':
        name = request.form['name']
        contact = request.form['contact']
        id_proof = request.form['id_proof']
        customer.update_customer(customer_id, name, contact, id_proof)
        return redirect(url_for('main.customers'))

    customers = customer.get_customers()
    customer_to_edit = customers[customer_id]
    return render_template('edit_customer.html', customer=customer_to_edit, customer_id=customer_id)

@bp.route('/delete_customer/<int:customer_id>', methods=['POST'])
def delete_customer(customer_id):
    customer.delete_customer(customer_id)
    return redirect(url_for('main.customers'))

@bp.route('/rooms', methods=['GET', 'POST'])
def rooms():
    if request.method == 'POST':
        room_number = request.form['room_number']
        room_type = request.form['room_type']
        price = request.form['price']
        availability = request.form['availability']
        room.add_room(room_number, room_type, price, availability)
        return redirect(url_for('main.rooms'))

    rooms = room.get_rooms()
    return render_template('rooms.html', rooms=rooms)

@bp.route('/edit_room/<int:room_id>', methods=['GET', 'POST'])
def edit_room(room_id):
    if request.method == 'POST':
        room_number = request.form['room_number']
        room_type = request.form['room_type']
        price = request.form['price']
        availability = request.form['availability']
        room.update_room(room_id, room_number, room_type, price, availability)
        return redirect(url_for('main.rooms'))

    rooms = room.get_rooms()
    room_to_edit = rooms[room_id]
    return render_template('edit_room.html', room=room_to_edit, room_id=room_id)

@bp.route('/delete_room/<int:room_id>', methods=['POST'])
def delete_room(room_id):
    room.delete_room(room_id)
    return redirect(url_for('main.rooms'))

@bp.route('/bookings', methods=['GET', 'POST'])
def bookings():
    if request.method == 'POST':
        customer_id = request.form['customer_id']
        room_number = request.form['room_number']
        checkin_date = request.form['checkin_date']
        checkout_date = request.form['checkout_date']
        booking.add_booking(customer_id, room_number, checkin_date, checkout_date)
        return redirect(url_for('main.bookings'))

    bookings = booking.get_bookings()
    customers = customer.get_customers()
    rooms = room.get_rooms()
    return render_template('bookings.html', bookings=bookings, customers=customers, rooms=rooms)

@bp.route('/edit_booking/<int:booking_id>', methods=['GET', 'POST'])
def edit_booking(booking_id):
    if request.method == 'POST':
        customer_id = request.form['customer_id']
        room_number = request.form['room_number']
        checkin_date = request.form['checkin_date']
        checkout_date = request.form['checkout_date']
        booking.update_booking(booking_id, customer_id, room_number, checkin_date, checkout_date)
        return redirect(url_for('main.bookings'))

    bookings = booking.get_bookings()
    booking_to_edit = bookings[booking_id]
    customers = customer.get_customers()
    rooms = room.get_rooms()
    return render_template('edit_booking.html', booking=booking_to_edit, booking_id=booking_id, customers=customers, rooms=rooms)

@bp.route('/delete_booking/<int:booking_id>', methods=['POST'])
def delete_booking(booking_id):
    booking.delete_booking(booking_id)
    return redirect(url_for('main.bookings'))

@bp.route('/billing', methods=['GET', 'POST'])
def billing_page():
    if request.method == 'POST':
        booking_id = request.form['booking_id']
        total_bill, current_booking, number_of_nights = billing.calculate_bill(booking_id)
        customers = customer.get_customers()
        return render_template('billing.html', total_bill=total_bill, booking=current_booking, nights=number_of_nights, customers=customers, bookings=booking.get_bookings())

    bookings = booking.get_bookings()
    customers = customer.get_customers()
    return render_template('billing.html', bookings=bookings, customers=customers)
