from django.urls import path
from health_history.views import Condtion, Medications, AllergyView

urlpatterns = [
        path('condition/', Condtion.as_view()),
        path('condition/<int:id>', Condtion.as_view()),
        path('medication/', Medications.as_view()),
        path('medication/<int:id>', Medications.as_view()),
        path('allergy/', AllergyView.as_view()),
        path('allergy/<int:id>', AllergyView.as_view()),
]
