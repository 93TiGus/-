
import requests
import datetime

apikey ='dfde6312425a930638bcd2d3eed4198b'
city = 'kalasin'
url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={apikey}'

data = requests.get(url).json()


weater_des = data['weather'][0]['description']
temp = data['main']['temp'] - 273.15

today = datetime.datetime.now().strftime("%Y-%m-%d || %H:%M:%S")

print("-------------------------")
print(f"The waether in {city} is : {temp: .2f}")