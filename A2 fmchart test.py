import requests
import webbrowser

url = "https://www.theaudiodb.com/api/v1/json/2/search.php?s=coldplay"
response = requests.get(url)
data = response.json()

if data.get("artists"):
    chart_url = data["artists"][0].get("strLastFMChart")
    
    if chart_url:
        webbrowser.open(chart_url)
