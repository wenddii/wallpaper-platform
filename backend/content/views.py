from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Day,AppConfig
from .serializers import DaySerializer,AppConfigSerializer


class TodayView(APIView):

    def get(self, request):
        day_number = 1

        # Get the Day object
        day = Day.objects.get(day_number=day_number)
        # Serialize it
        serializer = DaySerializer(day)
        # Return the serialized data
        return Response(serializer.data)
    
class AppConfigView(APIView):

    def get(self, request):
        app_config, _ = AppConfig.objects.get_or_create(pk=1)

        serializer = AppConfigSerializer(app_config)

        return Response(serializer.data)