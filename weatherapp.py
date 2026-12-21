import requests

API_KEY='YOUR_API_KEY'

city=input('Enter city name: ')

url='https://api.openweathermap.org/data/2.5/weather'

params={
    'q':city,
    'appid':API_KEY,
    'units':'metric'

}

response=requests.get(url,params=params)

if response.status_code==200:
    data=response.json()

    print('\n---------WEATHER REPORT---------')
    print('City: ',data['name'])
    print('Temperature: ',data['main']['temp'],'°c')
    print('Weather: ',data['weather'][0]['description'])
    print('Humidity: ',data['main']['humidity'],'%')
    print('Wind speed: ',data['wind']['speed'],'m/s')

else:
    print('City not found or API error')
    
