from django.shortcuts import render, HttpResponse
import json
import requests

# Create your views here.
def weather(request):
   if request.method== 'POST':
      city= request.POST['city']
      source='http://api.openweathermap.org/data/2.5/weather?q={}&units=imperial&appid=63a7518d6f59e09ff0d156b022d28bf3'
      list_of_data=requests.get(source.format(city)).json()
      data={
         'country_code': str(list_of_data['sys']['country']),
         'coordinates': str(list_of_data['coord']['lon']) + '' + str(list_of_data['coord']['lat']),
         'temp': round((list_of_data['main']['temp']-32)*5.0/9.0,2),
         'humidty':str(list_of_data['main']['humidity']),
      }
   else:
      data={}
   
   return render(request, 'weather.html', data)