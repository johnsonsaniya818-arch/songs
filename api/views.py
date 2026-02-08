from django.shortcuts import render

from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView
from rest_framework.response import Response
from rest_framework import authentication,permissions

from api.serilaizers import UserSerializer,SongsSerializer
from api.models import Songs
from api.permissions import IsOwner

class SignUpView(CreateAPIView):

    serializer_class=UserSerializer

class SongCreateList(CreateAPIView,ListAPIView):

    serializer_class=SongsSerializer

    authentication_classes=[authentication.TokenAuthentication]

    permission_classes=[permissions.IsAuthenticated]

    def perform_create(self, serializer):
        return serializer.save(owner=self.request.user)
    
    def get_queryset(self):
        return Songs.objects.filter(owner=self.request.user)
    
class SongReteriveUpdateDelete(RetrieveAPIView,UpdateAPIView,DestroyAPIView):

    serializer_class=SongsSerializer

    authentication_classes=[authentication.TokenAuthentication]

    permission_classes=[IsOwner]

    queryset=Songs.objects.all()
    
