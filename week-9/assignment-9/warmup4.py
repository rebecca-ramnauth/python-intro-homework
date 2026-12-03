
import requests

# Store the intentionally invalid URL
url = "https://thisurldoesnotexist.example.com"

# Try to send a request to the URL
try:
    response = requests.get(url)

    # Check whether the HTTP response indicates an error
    response.raise_for_status()

    # Convert the JSON response into Python data
    data = response.json()

    # Display the response data
    print(data)

# Catch request-related errors
except requests.exceptions.RequestException as error:
    print("An error occurred:", error)
