
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('user/', include('user.urls')),
    path('health_history/', include('health_history.urls')),
    path('food_photo_analyzer/', include('food_photo_analyzer.urls')),
]
