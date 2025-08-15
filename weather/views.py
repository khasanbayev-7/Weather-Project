import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@api_view(['POST'])
def get_weather(request):

    city = request.data.get("city", None)

    # hozircha faqat uzb shaharlarini qo'llab-quvvatlaydi
    cities = {
        "Tashkent": {"lat": 41.3111, "lon": 69.2797},
        "Namangan": {"lat": 40.9983, "lon": 71.6726},
        "Andijon": {"lat": 40.7821, "lon": 72.3442},
        "Fargona": {"lat": 40.3899, "lon": 71.7833},
        "Samarqand": {"lat": 39.6542, "lon": 66.9597},
        "Buxoro": {"lat": 39.7747, "lon": 64.4286},
        "Xiva": {"lat": 41.3790, "lon": 60.3633},
        "Nukus": {"lat": 42.4611, "lon": 59.6167},
        "Jizzax": {"lat": 40.1167, "lon": 67.8333},
        "Qarshi": {"lat": 38.8606, "lon": 65.7906},
        "Termiz": {"lat": 37.2242, "lon": 67.2783},
        "Navoi": {"lat": 40.0844, "lon": 65.3792},
        "Guliston": {"lat": 40.4897, "lon": 68.7842},
    }

    if not city or city not in cities:
        return Response(
            {"error": "City not supported or not provided"},
            status=status.HTTP_400_BAD_REQUEST,
        )

    lat = cities[city]["lat"]
    lon = cities[city]["lon"]

    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    r = requests.get(url).json()

    data = {
        "city": city,
        "temperature": r["current_weather"]["temperature"],
        "windspeed": r["current_weather"]["windspeed"],
        "time": r["current_weather"]["time"],
    }

    return Response(data, status=status.HTTP_200_OK)
