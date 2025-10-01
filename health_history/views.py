from rest_framework import status
from rest_framework.views import APIView, Response
from rest_framework.permissions import IsAuthenticated
from health_history.models import Condition, Medication, Allergy
from health_history.serializer import ConditionSerializer, MedicationSerializer, AllergySerializer


class Condtion(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serialize_condition = ConditionSerializer(data= request.data)
        if serialize_condition.is_valid():
            serialize_condition.save()
            return Response({
                "message": "Condition created successfully",
                "data": serialize_condition.data
            }, status=status.HTTP_201_CREATED)
        
        return Response({
            "message": serialize_condition.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    
    def get(self, request, id= None):

        if id:
            try:
                condition = Condition.objects.get(id = id)
            except Condition.DoesNotExist:
                return Response({
                    "message": "Condition not found"
                }, status=status.HTTP_404_NOT_FOUND)
            serialize_condition = ConditionSerializer(condition)
            return Response({
                "message": "Condition retrieved successfully",
                "data": serialize_condition.data
            }, status=status.HTTP_200_OK)
        
        condition = Condition.objects.all()
        serialize_condition = ConditionSerializer(condition, many =True)
        return Response({
            "message": "Conditions fetched successfully",
            "data": serialize_condition.data
        }, status=status.HTTP_200_OK)
    


    def put(self, request, id= None):
        try:
            condition = Condition.objects.get(id = id)
        except Condition.DoesNotExist:
            return Response({
                    "message": "Condition not found"
                }, status=status.HTTP_404_NOT_FOUND)
        serialize_condition = ConditionSerializer(condition, data = request.data, partial=True)
        if serialize_condition.is_valid():
            serialize_condition.save()
            return Response({
                "message": "Condition update successfully",
                "data": serialize_condition.data
            }, status=status.HTTP_200_OK)
    
        return Response({
            "message": serialize_condition.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, id):
        try: 
            condition = Condition.objects.get(id = id)
        except Condition.DoesNotExist:
            return Response({
                    "message": "Condition not found"
                }, status=status.HTTP_404_NOT_FOUND)
        
        condition.delete()
        return Response({
                "message": "Condition Delete successfully",
            }, status=status.HTTP_200_OK)
    





class Medications(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serialize_medication = MedicationSerializer(data= request.data)
        if serialize_medication.is_valid():
            serialize_medication.save()
            return Response({
                "message": "Medication created successfully",
                "data": serialize_medication.data
            }, status=status.HTTP_201_CREATED)
        
        return Response({
            "message": serialize_medication.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    

    def get(self, request, id= None):

        if id:
            try:
                medication = Medication.objects.get(id = id)
            except Medication.DoesNotExist:
                return Response({
                    "message": "Medication not found"
                }, status=status.HTTP_404_NOT_FOUND)
            serialize_medication = MedicationSerializer(medication)
            return Response({
                "message": "Medication retrieved successfully",
                "data": serialize_medication.data
            }, status=status.HTTP_200_OK)
        
        medication = Medication.objects.all()
        serialize_medication = MedicationSerializer(medication, many =True)
        return Response({
            "message": "Medication fetched successfully",
            "data": serialize_medication.data
        }, status=status.HTTP_200_OK)


    def put(self, request, id= None):
        try:
            medication = Medication.objects.get(id = id)
        except Medication.DoesNotExist:
            return Response({
                    "message": "Medication not found"
                }, status=status.HTTP_404_NOT_FOUND)
        serialize_medication = MedicationSerializer(medication, data = request.data, partial=True)
        if serialize_medication.is_valid():
            serialize_medication.save()
            return Response({
                "message": "Medication update successfully",
                "data": serialize_medication.data
            }, status=status.HTTP_200_OK)
    
        return Response({
            "message": serialize_medication.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    

    def delete(self, request, id):
        try: 
            medication = Medication.objects.get(id = id)
        except Medication.DoesNotExist:
            return Response({
                    "message": "Medication not found"
                }, status=status.HTTP_404_NOT_FOUND)
        
        medication.delete()
        return Response({
                "message": "Medication Delete successfully",
            }, status=status.HTTP_200_OK)


    

class AllergyView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serialize_allergy = AllergySerializer(data= request.data)
        if serialize_allergy.is_valid():
            serialize_allergy.save()
            return Response({
                "message": "Allergy created successfully",
                "data": serialize_allergy.data
            }, status=status.HTTP_201_CREATED)
        
        return Response({
            "message": serialize_allergy.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    


    def get(self, request, id= None):
        if id:
            try:
                allergy = Allergy.objects.get(id = id)
            except AllergyView.DoesNotExist:
                return Response({
                    "message": "Allergy not found"
                }, status=status.HTTP_404_NOT_FOUND)
            serialize_allergy = AllergySerializer(allergy)
            return Response({
                "message": "Allergy retrieved successfully",
                "data": serialize_allergy.data
            }, status=status.HTTP_200_OK)
        
        allergy = Allergy.objects.all()
        serialize_allergy = AllergySerializer(allergy, many =True)
        return Response({
            "message": "Allergy fetched successfully",
            "data": serialize_allergy.data
        }, status=status.HTTP_200_OK)



    def put(self, request, id= None):
        try:
            allergy = Allergy.objects.get(id = id)
        except Allergy.DoesNotExist:
            return Response({
                    "message": "Allergy not found"
                }, status=status.HTTP_404_NOT_FOUND)
        serialize_allergy = AllergySerializer(allergy, data = request.data, partial=True)
        if serialize_allergy.is_valid():
            serialize_allergy.save()
            return Response({
                "message": "Allergy update successfully",
                "data": serialize_allergy.data
            }, status=status.HTTP_200_OK)
    
        return Response({
            "message": serialize_allergy.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    
    
    def delete(self, request, id):
        try: 
            allergy = Allergy.objects.get(id = id)
        except Allergy.DoesNotExist:
            return Response({
                    "message": "Allergy not found"
                }, status=status.HTTP_404_NOT_FOUND)
        
        allergy.delete()
        return Response({
                "message": "Allergy Delete successfully",
            }, status=status.HTTP_200_OK)
