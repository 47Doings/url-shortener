# URL Shortener

A RESTful URL shortening service built with Flask and SQLite.

## Features
- Shorten long URLs into short codes
- Retrieve original URLs from short codes
- Update existing short URLs
- Delete short URLs
- Track access statistics

## Tech Stack
- Python
- Flask
- SQLAlchemy
- SQLite

## Installation

1. Clone the repository
   
   git clone https://github.com/47Doings/url-shortener.git

2. Install dependencies
   
   pip install -r requirements.txt

3. Run the app
   
   python app.py

4. Open your browser and go to http://127.0.0.1:5000

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /shorten | Create a short URL |
| GET | /shorten/:code | Retrieve original URL |
| PUT | /shorten/:code | Update a short URL |
| DELETE | /shorten/:code | Delete a short URL |
| GET | /shorten/:code/stats | Get access statistics |