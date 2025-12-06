from rest_framework import serializers
from .models import UserMaster,EmployeeMaster
from django.contrib.auth.hashers import make_password
from drf_extra_fields.fields import Base64ImageField

class UserSerialiser(serializers.ModelSerializer):
    class Meta:
        model=UserMaster
        fields="__all__"
        extra_kwargs={
            "password":{"write_only":True},
            }
    def create(self, validated_data):
        validated_data['password'] = make_password(validated_data['password'])
        return super().create(validated_data)
class EmployeeSerializer(serializers.ModelSerializer):
    photo = Base64ImageField(required=False, allow_null=True)
    class Meta:
        model = EmployeeMaster
        fields = "__all__"