from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Simple in-memory data for rooms
rooms = [
    {'id': 1, 'name': 'Single Room', 'price': 100, 'available': True},
    {'id': 2, 'name': 'Double Room', 'price': 150, 'available': True},
    {'id': 3, 'name': 'Suite', 'price': 250, 'available': True}
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/rooms')
def view_rooms():
    return render_template('rooms.html', rooms=rooms)

@app.route('/book/<int:room_id>', methods=['GET', 'POST'])
def book_room(room_id):
    room = next((r for r in rooms if r['id'] == room_id), None)
    if not room or not room['available']:
        return "Room not available", 404

    if request.method == 'POST':
        name = request.form['name']
        nights = int(request.form['nights'])
        total = room['price'] * nights
        room['available'] = False  # Mark as booked
        return f"Booking confirmed for {name}. Total: ${total}"

    return render_template('book.html', room=room)

if __name__ == '__main__':
    app.run(debug=True)
