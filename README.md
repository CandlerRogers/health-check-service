# Health Check Service

Health Check Service is a Flask REST API that checks the availability of other HTTP microservices.

It accepts a list of services, sends HTTP requests to their health endpoints, and reports whether each service is online, offline, unhealthy, or unresponsive.

## Technology Stack

- Python
- Flask
- Requests
- REST API / JSON

## Features

- Check multiple microservices in one request
- Identify online and offline services
- Detect HTTP errors and request timeouts
- Continue checking remaining services when one fails
- Restrict health checks to approved service URLs

## Installation

Clone the repository:

```powershell
git clone https://github.com/CandlerRogers/health-check-service.git
cd health-check-service
```

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Start the service:

```powershell
python app.py
```

The Health Check Service runs at:

`http://127.0.0.1:5004`

## API Endpoint

**POST /health/check**

Accepts a JSON object containing a list of services to check.

Example request:

```json
{
  "services": [
    {
      "name": "User Service",
      "url": "http://127.0.0.1:5001/health"
    },
    {
      "name": "Stock Data Service",
      "url": "http://127.0.0.1:5003/health"
    }
  ]
}
```

Example response:

```json
{
  "results": [
    {
      "name": "User Service",
      "url": "http://127.0.0.1:5001/health",
      "status": "online",
      "http_status": 200
    },
    {
      "name": "Stock Data Service",
      "url": "http://127.0.0.1:5003/health",
      "status": "offline",
      "http_status": null
    }
  ]
}
```

## Health Status Values

| Status | Description |
|---|---|
| `online` | Service responds with HTTP 200 |
| `offline` | Service cannot be reached |
| `unhealthy` | Service responds with an HTTP status other than 200 |
| `unresponsive` | Service exceeds the configured request timeout |

The default request timeout is 5 seconds.

## Configuration

Approved service URLs are defined in the `ALLOWED_SERVICES` collection in `app.py`.

By default, the service supports local health endpoints on ports 5001, 5002, and 5003.

Additional trusted service URLs can be added.

## Development Notes

It is intended for local development and testing only.