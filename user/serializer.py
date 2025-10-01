from rest_framework import serializers
from rest_framework.response import Response
from rest_framework import  status
from user.models import User
from .models import OTP
from django.contrib.auth.hashers import make_password, check_password



class UserCreate(serializers.ModelSerializer):
    
    class Meta:
        model = User
        fields = ['id', 'name', 'email', 'password']

        extra_kwargs = {
            'password': {'write_only': True}
        }
    def create(self, validated_data):
        validated_data['password'] = make_password(validated_data['password'])
        return User.objects.create(**validated_data)

    def validate_password(self, value):
        if len(value) < 8:
            raise serializers.ValidationError('Weak Password')
        return value
    

class LogInSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()

    def validate(self, data):
        email = data['email']
        password = data['password']

        try:
            db_user = User.objects.get(email= email)
        except User.DoesNotExist:
            raise serializers.ValidationError("User Does Not Exist")
        
        if not check_password(password, db_user.password):
            raise serializers.ValidationError({"error message": "Invalid email or password"})
        
        if db_user.is_active == False:
            raise serializers.ValidationError("Your account is not verified. Please check your email for the OTP and verify your account.")


        data['user'] = db_user
        return data
 





class VerifyEmailSerializer(serializers.Serializer):
    email = serializers.EmailField()
    otp = serializers.CharField(max_length=6)

    def validate(self, data):
        email = data['email']
        otp = data['otp']

        try:
            db_user = User.objects.get(email= email)
        except User.DoesNotExist:
            raise serializers.ValidationError("Email Does Not Exist")
        
        try:
            db_otp = OTP.objects.get(user = db_user)
        except OTP.DoesNotExist:
            raise serializers.ValidationError("OTP not found")
        
        if db_otp.is_expired():
            raise serializers.ValidationError("OTP expired")

        if db_otp.otp != otp:
            raise serializers.ValidationError("Invalid OTP")
        return data

    def save(self, **kwargs):
        email = self.validated_data['email']

        db_user = User.objects.get(email = email)
        db_user.is_active = True
        db_user.save()
        return db_user



    

class ForgetPassword(serializers.Serializer):
        email = serializers.EmailField()

        def validate_email(self, value):
            
            if not User.objects.filter(email=value).exists():
                raise serializers.ValidationError("No account found with this email.")
            return value



class OTPVerifySerializer(serializers.Serializer):
    email = serializers.EmailField()
    otp = serializers.CharField(max_length=6)
    new_password = serializers.CharField()
    confirm_password = serializers.CharField()


    def validate(self, data):
        email = data['email']
        otp = data['otp']
        new_password = data['new_password']
        confirm_password = data['confirm_password']  

        try:
            db_user = User.objects.get(email= email)
        except User.DoesNotExist:
            raise serializers.ValidationError("Email Does Not Exist")
        
        try:
            db_otp = OTP.objects.get(user = db_user)
        except OTP.DoesNotExist:
            raise serializers.ValidationError("OTP not found")
        
        if db_otp.is_expired():
            raise serializers.ValidationError("OTP expired")

        if db_otp.otp != otp:
            raise serializers.ValidationError("Invalid OTP")
        
        if new_password != confirm_password:
            raise serializers.ValidationError("New password and Confirm password mismatch")    

        return data

    def save(self, **kwargs):
        email = self.validated_data['email']
        new_password = self.validated_data['new_password'] 

        db_user = User.objects.get(email = email)
        db_user.password = make_password(new_password)

        db_user.save()
        return db_user
        

