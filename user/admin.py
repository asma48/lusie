from django.contrib import admin
from user.models import User, OTP




@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'email' , 'password']

@admin.register(OTP)
class OTPAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'otp']


