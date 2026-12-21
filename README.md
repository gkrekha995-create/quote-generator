# Quote Generator with History

## Project Description
A Flask-based Quote Generator that fetches random quotes from an external API and stores quote history in an SQLite database.

## Features
- Fetch random quotes.
- Display quote and author.
- Store quotes in SQLite.
- Display the latest 10 quotes.
- Prevent duplicate quotes.
- Handle API errors.

## Technologies Used
- Python
- Flask
- HTML and CSS
- JavaScript
- SQLite
- DummyJSON Quotes API

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python app.py
```

Open your browser:

http://127.0.0.1:5000

## Database
SQLite automatically creates the quotes.db database when the application starts.