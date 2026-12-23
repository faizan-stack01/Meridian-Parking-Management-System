# Meridian Parking Management System

Meridian Parking Management System is a vehicle parking solution consisting of a Python-based console application, MySQL database integration, and a responsive website interface.

The system helps manage vehicle registration, parking slot allocation, vehicle departures, parking charges, and parking records.

## Features

### Python Console Application
- Vehicle Registration
- Check Available Parking Slots
- Automatic Parking Slot Assignment Based on Vehicle Type
- Vehicle Departure Management
- Parking Fee Calculation
- View Parking Records
- Matplotlib Bar Chart for Vehicle Statistics

### Website Interface
- Professional Landing Page
- Parking Facilities
- Parking Rates
- Parking Guidelines
- Inquiry Form
- Responsive Design

## Technologies Used

- Python
- MySQL
- HTML5
- CSS3
- Bootstrap 5
- JavaScript
- Matplotlib

## Database

The project uses MySQL with the following tables:

- Vehicles
- Parking_Slots
- Parking_Records

## Project Structure

```text
Meridian-Parking-Management-System/
│
├── index.html
├── facility.html
├── rates.html
├── guidelines.html
├── inquiry.html
│
├── css/
│   ├── components.css
│   ├── guidelines.css
│   ├── inquiry.css
│   ├── landing.css
│   └── theme.css
│
├── images/
│
├── main.py
├── connection.py
│
└── README.md
```

## Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Install Required Python Libraries

```bash
pip install mysql-connector-python matplotlib
```

### 3. Configure MySQL Database

- Install and open MySQL.
- Create a database named `Meridian_Parking`.
- Create the required tables: `Vehicles`, `Parking_Slots`, and `Parking_Records`.
- Add your local MySQL connection settings in `connection.py`.

### 4. Run the Console Application

```bash
python main.py
```

### 5. Run the Website

Open `index.html` in your web browser.

## Team Collaboration

This project is developed collaboratively. Different team members contribute to separate website pages and project components through GitHub.

## Project Name

**Meridian Parking Management System**