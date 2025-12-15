
from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import bookmodel
from .serializers import bookserializer
from rest_framework.permissions import IsAuthenticated
from .permissions import userauthorisation
# Create your views here.
class book(ModelViewSet):
    permission_classes=[IsAuthenticated,userauthorisation]## all datas are preserved..
    serializer_class=bookserializer
    queryset=bookmodel.objects.all()
    
   

