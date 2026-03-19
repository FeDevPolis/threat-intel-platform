from django.urls import path
from .views import StartCaptureView, PacketListView, PacketStatsView


urlpatterns = [
    path('start/',   StartCaptureView.as_view()),
    path('packets/', PacketListView.as_view()),
    path('stats/',   PacketStatsView.as_view()),
]