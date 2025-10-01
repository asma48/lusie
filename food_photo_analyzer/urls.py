from django.urls import path
from food_photo_analyzer.views import FoodImageAnalyzer



urlpatterns = [
    path('', FoodImageAnalyzer.as_view(), name= 'food-neutrition-analyzer'),
]