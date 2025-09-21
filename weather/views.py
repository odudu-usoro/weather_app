import requests
from django.shortcuts import render
from django.conf import settings

# Create your views here.
def weather_view(request):
    city_weather = None
    message_error = None

    if request.method == 'POST':
        city_name = request.POST.get('city')
        api_key = settings.OWM_API_KEY
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=metric"
        print(url)

        try:
            #  MAKE THE API REQUEST
            response = requests.get(url)
            print("Http status Code:", response.status_code)
            response.raise_for_status()

            #  PARSE THE RESPONSE
            data = response.json()
            print("Full API Response:", data)

            if data['cod'] != 200:
                print("API returned an error code:", data['cod'])
                message_error = f"City not found. (API Error: {data['cod']})"

            else:
                #  EXTRACT THE DATA WE CARE ABOUT
                city_weather = {
                    'city': city_name,
                    'temperature': data['main']['temp'],
                    'description': data['weather'][0]['description'].title(),
                    'icon': data['weather'][0]['icon'],
                }
        
        except requests.exceptions.HTTPError:
            message_error = "A network or HTTP error has occured. Please try again."
        except Exception as e:
            message_error = "Oops! Something went wrong. ({e})"

    return render(request, 'weather/index.html', {'weather': city_weather, 'error_message': message_error})