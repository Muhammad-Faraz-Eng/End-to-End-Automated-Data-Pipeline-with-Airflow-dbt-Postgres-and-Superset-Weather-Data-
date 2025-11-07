import requests
key = '<placeholder>'
# Define the URL as a standard string with a placeholder
url = "https://api.weatherstack.com/current?access_key={key}&query={city}"

def fetch_data(city: str):
    try:
        complete_url = url.format(key=key, city=city)
        response = requests.get(complete_url)
        response.raise_for_status()

        data = response.json()

        # If API error, log it but NEVER return None
        if 'error' in data:
            print(f"❌ Weatherstack API Error for {city}: {data['error']['info']}")
            return None  # Explicit return so main() can handle it

        return data

    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error for {city}: {e}")
        return None
    except requests.exceptions.RequestException as e:
        print(f"General Error fetching data for {city}: {e}")
        return None
