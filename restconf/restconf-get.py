import os
import requests
from requests.auth import HTTPBasicAuth
from urllib3.exceptions import InsecureRequestWarning

# Disable certificate warnings for the lab's self-signed HTTPS certificate.
requests.packages.urllib3.disable_warnings(
    category=InsecureRequestWarning
)

# Switch information from environment variables.
HOST = "192.168.100.4"
USERNAME = os.getenv("NETWORK_USER")
PASSWORD = os.getenv("NETWORK_PASSWORD")

if not USERNAME or not PASSWORD:
    raise SystemExit(
        "Set NETWORK_USER and NETWORK_PASSWORD first."
    )

# RESTCONF interface resource.
URL = (
    f"https://{HOST}/restconf/data/"
    "ietf-interfaces:interfaces"
)

# RESTCONF headers.
HEADERS = {
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json"
}

try:
    # Send GET request.
    response = requests.get(
        URL,
        headers=HEADERS,
        auth=HTTPBasicAuth(USERNAME, PASSWORD),
        verify=False,
        timeout=15
    )

    # Display HTTP response.
    print(response)

    # Stop if the request failed.
    response.raise_for_status()

    # Display returned interface information.
    print(response.json())

except requests.exceptions.RequestException as error:
    print(f"RESTCONF request failed: {error}")