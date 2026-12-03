
# Import libraries
import os
import requests

# Retrieve the API key from the environment variable
API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

# Check whether the API key is available
if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()

# Store the API URL with the country information we want
url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population&limit=100"

# Prepare the authorization header using the API key
headers = {"Authorization": f"Bearer {API_KEY}"}

# Set the starting position for pagination
offset = 0

# Create an empty list to store all retrieved countries
all_country_data = []

# Try to retrieve country data from the API
try:
    while True:

        # Add the current offset to the API URL
        page_url = f"{url}&offset={offset}"

        # Send the API request
        response = requests.get(page_url, headers=headers)

        # Check whether the request returned an HTTP error
        response.raise_for_status()

        # Convert the JSON response into Python data
        data = response.json()

        # Retrieve the countries from this page
        page_countries = data["data"]["objects"]

        # Add these countries to the complete list
        all_country_data.extend(page_countries)

        # Check whether another page is available
        if not data["data"]["meta"]["more"]:
            break

        # Move to the next page
        offset += 100

# Catch request-related errors
except requests.exceptions.RequestException as error:
    print("An error occurred:", error)
    exit()

# Create an empty list to store organized country information
countries = []

# Go through each country in the API response
for country in all_country_data:

    # Extract the country name
    name = country["names"]["common"]

    # Check whether a capital is available
    if country["capitals"]:
        capital = country["capitals"][0]["name"]
    else:
        capital = "N/A"

    # Extract the region
    region = country["region"]

    # Extract the population
    population = country["population"]

    # Organize the country information into a dictionary
    country_info = {
        "name": name,
        "capital": capital,
        "region": region,
        "population": population
    }

    # Add the country dictionary to the countries list
    countries.append(country_info)


# Create a function to search for countries by name
def search_country(countries, search_term):

    # Create an empty list to store matching countries
    matches = []

    # Go through each country in the list
    for country in countries:

        # Check whether the search term appears in the country name
        if search_term.lower() in country["name"].lower():
            matches.append(country)

    # Return the list of matching countries
    return matches


# Create a function to filter countries by region
def filter_by_region(countries, selected_region):

    # Create an empty list to store matching countries
    matching_countries = []

    # Go through each country in the list
    for country in countries:

        # Check whether the country belongs to the selected region
        if country["region"].lower() == selected_region.lower():
            matching_countries.append(country)

    # Sort matching countries by population, highest to lowest
    matching_countries.sort(
        key=lambda country: country["population"],
        reverse=True
    )

    # Return the sorted list
    return matching_countries


# Display the menu until the user chooses to quit
while True:

    print("\n=== Country Explorer ===")
    print("1. Search by name")
    print("2. Filter by region")
    print("3. Quit")

    # Ask the user to choose an option
    choice = input("Choose an option (1-3): ")

    # Search for a country by name
    if choice == "1":

        # Ask the user for a country name
        search_term = input("Search: ")

        # Search for matching countries
        results = search_country(countries, search_term)

        # Display the results
        if results:
            for country in results:
                print(
                    f'{country["name"]} — Capital: {country["capital"]} '
                    f'| Region: {country["region"]} '
                    f'| Population: {country["population"]:,}'
                )
        else:
            print("No countries found.")

    # Filter countries by region
    elif choice == "2":

        # Ask the user which region to display
        selected_region = input("Enter a region: ")

        # Find countries belonging to that region
        results = filter_by_region(countries, selected_region)

        # Display the results
        if results:
            for country in results:
                print(
                    f'{country["name"]} — Capital: {country["capital"]} '
                    f'| Region: {country["region"]} '
                    f'| Population: {country["population"]:,}'
                )
        else:
            print("No countries found in this region.")

    # Quit the program
    elif choice == "3":
        print("Goodbye!")
        break

    # Handle invalid menu choices
    else:
        print("Invalid choice. Please enter 1, 2, or 3.")
