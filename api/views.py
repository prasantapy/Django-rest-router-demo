from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from api.models import Job_Profile
from api.serializers import  ProfileSerializer

class profile_ModelViewSet(ModelViewSet):
    queryset=Job_Profile.objects.all()
    serializer_class=ProfileSerializer
