import requests

def get_address(lat, lon, access_key):
    url = "http://api.positionstack.com/v1/reverse"
    params = {
        'access_key': access_key,
        'query': f"{lat},{lon}",
        'limit': 1
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()

    results = data.get('data') or data.get('results') or data.get('data', {}).get('results')
    if not results:
        return None

    first = results[0]
    return first.get('label')

# Example usage:
access_key = "*****************************"
address = get_address(6.6778, 3.1654, access_key)
print(address)
