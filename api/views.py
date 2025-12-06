from django.shortcuts import render
from rest_framework.views import APIView
from .serialisers import UserSerialiser,EmployeeSerializer
from rest_framework import status
from rest_framework.response import Response
from django.contrib.auth.hashers import check_password
from .models import UserMaster,EmployeeMaster
from .services import create_token
from .decorators import is_authenticated
# Create your views here.

class UserRegisterView(APIView):
    def post(self,request):
        data=UserSerialiser(data=request.data)
        if data.is_valid():
            data=data.save()
            return Response({"message":"user registered successfully","data":UserSerialiser(data).data},status=201)
        return Response(data.errors, status=400)
    
class UserLoginView(APIView):
     def post(self,request):
        email = request.data.get("email")
        password = request.data.get("password")
        if not email or not password:
            return Response({"error": "Email and password are required"}, status=400)
        try:
            user = UserMaster.objects.get(email=email)
        except UserMaster.DoesNotExist:
            return Response({"error": "Invalid credentials"}, status=401)
        if not check_password(password,user.password):
            return Response({"error": "Invalid credentials"}, status=401)
        token = create_token(user)
        return Response({"message":"Login Success","token":token,"user": UserSerialiser(user).data},status=200)




class EmployeeView(APIView):
    @is_authenticated
    def post(self,request):
        data=EmployeeSerializer(data=request.data)
        if data.is_valid():
            try:
                user = UserMaster.objects.get(id=request.user_id)
            except UserMaster.DoesNotExist:
                return Response({"error": "User not found"}, status=404)
            employee=data.save(created_by=user)
                
            return Response({"message":"Employee created  successfully","data":EmployeeSerializer(employee).data},status=201)
        return Response(data.errors, status=400)
    @is_authenticated
    def get(self,request):
        employees=EmployeeMaster.objects.filter(is_deleted=False)
        serializer=EmployeeSerializer(employees,many=True)
        return Response({"message":"retrieved successfully","data":serializer.data}, status=200)
    @is_authenticated
    def delete(self,request,id):
        try:
            employee = EmployeeMaster.objects.get(id=id)
        except EmployeeMaster.DoesNotExist:
            return Response({"error": "Employee not found"}, status=404)
        employee.is_deleted=True
        employee.save()
        return Response({"message": "Employee deleted successfully"}, status=204)
    @is_authenticated
    def put(self,request,id):
        try:
            employee = EmployeeMaster.objects.get(id=id)
        except EmployeeMaster.DoesNotExist:
            return Response({"error": "Employee not found"}, status=404)
        serializer = EmployeeSerializer(employee, data=request.data, partial=True)
        if serializer.is_valid():
                serializer.save()
                return Response({"message": "Employee updated successfully", "data": serializer.data}, status=200)
        return Response(serializer.errors, status=400)

