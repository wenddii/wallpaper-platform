from django.urls import path
from .views import AppConfigView, TodayView


urlpatterns = [
    path('today/', TodayView.as_view(), name='today'),
    path("config/", AppConfigView.as_view(), name="config")
]