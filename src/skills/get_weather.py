import requests

def get_weather(location:str="Montreal") -> str :
    """
    Useful for getting the current weather in a specific city.
    Call this when the user asks about the weather.
    """
    url = f"https://wttr.in/{location}"
    response = requests.get(url)
    if response.status_code == 200 :
        return response.text
    else :
        return "Failed to retrieve weather data."