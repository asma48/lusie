from .models import User, OTP
from user.otp import Generate_OTP
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions, status
from rest_framework.permissions import AllowAny
from django.contrib.auth.hashers import check_password, make_password
from rest_framework_simplejwt.tokens import RefreshToken
from user.serializer import UserCreate, LogInSerializer, ForgetPassword, OTPVerifySerializer, VerifyEmailSerializer




class UserRegister(APIView):
    permission_classes = [AllowAny]
    def post(self, request):

        user = request.data
        serialize_user = UserCreate(data= user)
        if serialize_user.is_valid():
            email = serialize_user.validated_data["email"]
            serialize_user.save()
            result = Generate_OTP(email)
            if result["status"]:
                db_user = User.objects.get(email = email)
                OTP.objects.create(user=db_user, otp=result["otp"])
            return Response(data={"message": "Registration successful. An OTP has been sent to your email for verification."}, status=status.HTTP_200_OK)
        
        return Response(data = {"error message": serialize_user.errors}, status=status.HTTP_400_BAD_REQUEST)
    

class VerifyEmail(APIView):
    def post(self, request):
        serializer = VerifyEmailSerializer(data= request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Email verified successfully"}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class UserLogin(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        user = request.data
        email = user.get("email")
        password = user.get("password")

        if not email or not password:
            return Response(data = {"error message": "Email and password required"}, status=status.HTTP_400_BAD_REQUEST)
        
        user_serializer = LogInSerializer(data = request.data)
        if user_serializer.is_valid():
            db_user = user_serializer.validated_data["user"]
            refresh = RefreshToken.for_user(db_user)
            return Response(data ={
                "message": "User login successful",
                "email": db_user.email,
                'refresh': str(refresh),
                'access': str(refresh.access_token),
                })
        else:
            return Response(data = {"error message": user_serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
            
class SendOTP(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        
        serialize_email = ForgetPassword(data = request.data)
        if serialize_email.is_valid():
            email = serialize_email.validated_data["email"]
            result = Generate_OTP(email)
            if result["status"]:
                db_user = User.objects.get(email = email)
                OTP.objects.filter(user=db_user).delete()
                OTP.objects.create(user=db_user, otp=result["otp"])
                return Response(data={"message": "OTP is send to your email account"}, status=status.HTTP_200_OK)
        
        return Response(data = {"error message": serialize_email.errors}, status=status.HTTP_400_BAD_REQUEST)
    


class VerifyOTP(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        serializer = OTPVerifySerializer(data= request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "OTP verified successfully"}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class ResetPassword(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        email = request.data.get("email")
        new_password = request.data.get("new_password")
        confirm_password = request.data.get("confirm_password")
        if new_password != confirm_password:
            return Response(data = {"error message": "password does not match"}, status=status.HTTP_400_BAD_REQUEST)
        
        user = User.objects.get(email= email)
        if User.DoesNotExist:
            return Response({"error message": "User not found"}, status=status.HTTP_404_NOT_FOUND)
        user.password = make_password(new_password)
        user.save()
        return Response({"message": "Password reset successfully"}, status=status.HTTP_200_OK)
