from flask import Flask, jsonify, request
import requests

# Initialize the Flask application
app = Flask(__name__)

# Approved local microservice addresses
ALLOWED_SERVICES = {
    "http://127.0.0.1:5001/health",
    "http://127.0.0.1:5002/health",
    "http://127.0.0.1:5003/health",
    "http://127.0.0.1:5005/health"
}

REQUEST_TIMEOUT = 5


@app.route("/health/check", methods=["POST"])
def check_services():
    """Check the availability of requested microservices."""

    # Retrieve the JSON sent by the client
    data = request.get_json(silent=True)

    # Verify that the request contains a JSON object
    if not isinstance(data, dict):
        return jsonify({"error": "A JSON object is required"}), 400

    # Retrieve the list of services to check
    services = data.get("services")

    if not isinstance(services, list) or not services:
        return jsonify({"error": "A non-empty services list is required"}), 400

        # Store the results for each microservice
    results = []

    for service in services:

        # Validate each service entry
        if not isinstance(service, dict):
            return jsonify({"error": "Invalid service entry"}), 400

        name = service.get("name")
        url = service.get("url")

        if not isinstance(name, str) or not name.strip():
            return jsonify({"error": "Service name is required"}), 400

        if not isinstance(url, str) or url not in ALLOWED_SERVICES:
            return jsonify({"error": "Service URL is not permitted"}), 400

        try:
            # Send an HTTP GET request to the target service
            response = requests.get(url, timeout=REQUEST_TIMEOUT)

            # Determine whether the service responded successfully
            if response.status_code == 200:
                status = "online"
            else:
                status = "unhealthy"

            results.append({
                "name": name,
                "url": url,
                "status": status,
                "http_status": response.status_code
            })

        except requests.exceptions.Timeout as error:
            print(f"Timeout detected: {type(error).__name__}: {error}")

            results.append({
                "name": name,
                "url": url,
                "status": "unresponsive",
                "http_status": None
            })

        except requests.exceptions.RequestException as error:
            print(f"Connection error: {type(error).__name__}: {error}")

            results.append({
                "name": name,
                "url": url,
                "status": "offline",
                "http_status": None
            })

    # Return the completed health-check report
    return jsonify({"results": results}), 200


# Start the Flask development server
if __name__ == "__main__":
    app.run(port=5004, debug=True)