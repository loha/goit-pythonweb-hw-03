# Web Application - Message Board

A simple web application built with Python's built-in HTTP server that allows users to send and view messages.

## Features

- Home page (`/`) - Landing page with information
- Message form (`/message`) - Send messages with username and message content
- Messages view (`/read`) - View all saved messages using Jinja2 template
- Static resource serving (CSS, images)
- 404 error handling
- Data persistence in JSON format

## Requirements

- Python 3.10+
- Jinja2

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

### Local Development

Run the server:

```bash
python main.py
```

The server will start on `http://localhost:3000`

### Using Docker

Build and run with Docker Compose:

```bash
docker-compose up --build
```

The application will be available at `http://localhost:3000`

Data from `storage/data.json` is persisted using Docker volumes.

## Project Structure

```
.
├── main.py              # Main server application
├── index.html           # Home page
├── message.html         # Message form page
├── read.html            # Messages display page (Jinja2 template)
├── error.html           # 404 error page
├── style.css            # Stylesheet
├── logo.png             # Logo image
├── storage/
│   └── data.json        # Message storage
├── requirements.txt     # Python dependencies
├── Dockerfile           # Docker image configuration
└── docker-compose.yml   # Docker Compose configuration
```

## Routes

- `GET /` - Home page
- `GET /message` - Message form page
- `POST /message` - Submit a message
- `GET /read` - View all messages
- `GET /style.css` - CSS stylesheet
- `GET /logo.png` - Logo image
- `GET /*` - 404 error page for undefined routes

## Data Storage

Messages are stored in `storage/data.json` with the following format:

```json
{
  "2022-10-29 20:20:58.020261": {
    "username": "krabaton",
    "message": "First message"
  },
  "2022-10-29 20:21:11.812177": {
    "username": "Krabat",
    "message": "Second message"
  }
}
```

Each message is keyed by its timestamp using `datetime.now()`.
