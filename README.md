# Reverse Geocode with Positionstack API

A simple Python utility that performs **reverse geocoding** using the [Positionstack API](https://positionstack.com/).  
It converts latitude and longitude coordinates into a human-readable address.

---

## 🚀 Features
- Reverse geocode latitude & longitude into an address
- Uses the [Positionstack](https://positionstack.com/) free or paid API
- Lightweight and easy to use (only requires `requests` library)

---

## 📂 Project Structure
```perl
    reverse-geocode-positionstack/
│── reverse_geocode.py   # Main function to fetch address
│── requirements.txt     # Python dependencies
│── README.md            # Project documentation

```

---

## 📦 Installation

Clone the repository and install dependencies:

```bash
git clone https://github.com/<your-username>/reverse-geocode-positionstack.git
cd reverse-geocode-positionstack
pip install -r requirements.txt

```
---
## ⚡ Usage

from reverse_geocode import get_address

access_key = "YOUR_POSITIONSTACK_ACCESS_KEY"

# Example coordinates (Latitude, Longitude)
lat, lon = 6.6778, 3.1654

address = get_address(lat, lon, access_key)
print(address)

---

## Getting an API Key

Go to Positionstack

Sign up and get your API Access Key

Replace "YOUR_POSITIONSTACK_ACCESS_KEY" in the code with your key

---
## 📝 Example Output

```bash
Address, City, Country

```
---

## 📜 License

This project is licensed under the MIT License. Feel free to use and modify it.
