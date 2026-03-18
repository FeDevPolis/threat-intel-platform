from django.urls import path, include

urlpatterns = [
    path('api/capture/',   include('apps.capture.urls')),
    path('api/detection/', include('apps.detection.urls')),
    path('api/threats/',   include('apps.threats.urls')),
    path('api/alerts/',    include('apps.alerts.urls')),
    path('api/dashboard/', include('apps.dashboard.urls')),
]