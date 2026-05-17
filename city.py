import requests
data=requests.get("https://api.openweathermap.org/data/2.5/weather?q="+city_name+"&appid=97ebaa04a04f4f812990aebcbedd0635").json()

print(data)