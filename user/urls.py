from django.urls import path
from user.views import UserRegister, UserLogin, SendOTP, VerifyOTP, VerifyEmail

urlpatterns = [
    path('signup/', UserRegister.as_view(), name= 'signup'),
    path('signup/verify_email/', VerifyEmail.as_view(), name= 'email verification'),
    path('login/', UserLogin.as_view(), name= 'login'),
    path('forgotpassword/', SendOTP.as_view(), name= 'sendOTP'),
    path('verifyOTP/', VerifyOTP.as_view(), name= 'verifyOTP'),
]
