import requests
from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Usuario, PersonagemFavorito
from .serializers import UsuarioSerializer, PersonagemFavoritoSerializer

# fazendo a transcricao de json
class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer


class PersonagemFavoritoViewSet(viewsets.ModelViewSet):
    queryset = PersonagemFavorito.objects.all()
    serializer_class = PersonagemFavoritoSerializer

# Consumindo a API externa
@api_view(['GET'])
def listar_personagens(request):
    url = "https://hp-api.onrender.com/api/characters"
    response = requests.get(url)
    data = response.json()

    return Response(data)