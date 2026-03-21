from django.shortcuts import render
from rest_framework import viewsets
from .models import Usuario, PersonagemFavorito
from .serializers import UsuarioSerializer, PersonagemFavoritoSerializer

# Create your views here.
class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer


class PersonagemFavoritoViewSet(viewsets.ModelViewSet):
    queryset = PersonagemFavorito.objects.all()
    serializer_class = PersonagemFavoritoSerializer