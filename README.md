# Simple Hotel Booking App

A basic web application for hotel room booking built with Flask.

## Features

- View available rooms
- Book a room with name and number of nights
- Simple in-memory storage (resets on restart)

## Installation

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Run the app:
   ```
   python application.py
   ```

3. Open your browser to `http://127.0.0.1:5000/`

## Usage

- Navigate to the home page
- Click "View Available Rooms" to see options
- Click "Book Now" on an available room
- Fill in your name and number of nights
- Confirm booking

## Troubleshooting

- Ensure Flask is installed
- Check that port 5000 is not in use
- For production, set debug=False