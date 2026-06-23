# Smart Flood Monitoring System

A simple flood monitoring project for CTU Ginatilan Extension Campus.
It combines a Python Flask backend, SQLite logging, serial sensor input, and a Firebase-powered dashboard.

## Features

- Real-time water level dashboard
- Flood status indicator: SAFE / WARNING / DANGER
- Water level trend chart
- Recent flood history table
- Local storage in `flood.db`
- Firebase Realtime Database dashboard support

## Project Structure

- `app.py` - Flask app with endpoints for updating and reading flood data
- `database.py` - Creates the SQLite database and `flood_logs` table
- `serial_reader.py` - Reads water level from a serial sensor and sends data to the Flask backend
- `public/` - Static Firebase-hosted dashboard
- `static/` - Local frontend files
- `templates/` - Flask templates
- `firebase.json` - Firebase Hosting configuration
- `requirements.txt` - Python dependencies

## Requirements

- Python 3.8+
- `pip`
- `git`
- `pyserial` if using a serial sensor
- Firebase account if deploying the dashboard to Firebase Hosting

## Setup

1. Clone the repository:

```powershell
git clone https://github.com/Eljiedetuya/smart-flood-monitoring.git
cd smart-flood-monitoring
```

2. Create a virtual environment and install dependencies:

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

3. Initialize the SQLite database:

```powershell
python database.py
```

4. Start the Flask backend:

```powershell
python app.py
```

5. Run the sensor reader (adjust the COM port if needed):

```powershell
python serial_reader.py
```

## How it works

- `serial_reader.py` reads numeric water level values from a serial device
- It determines the flood status based on thresholds
- It sends JSON data to `http://127.0.0.1:5000/update`
- `app.py` stores the values in `flood.db`
- The frontend displays water level, status, history, and chart data

## Running the Dashboard

- For local Flask rendering, visit: `http://127.0.0.1:5000/`
- For Firebase Hosting, deploy the `public/` folder using Firebase CLI

## Notes

- The `public/index.html` dashboard currently uses Firebase Realtime Database configuration.
- If you want to use your own Firebase project, update the `firebaseConfig` object inside `public/index.html`.
- The repository currently ignores local database files with `.gitignore`.

## Author

Eljie Detuya

## Repository

https://github.com/Eljiedetuya/smart-flood-monitoring
