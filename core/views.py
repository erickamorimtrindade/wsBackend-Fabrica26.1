import requests
from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Usuario, PersonagemFavorito
from .serializers import UsuarioSerializer, PersonagemFavoritoSerializer

#Criando as views pro html
def home(request):
    return render(request, 'home.html')

def pagina_usuarios(request):
    return render(request, 'usuarios.html')

def pagina_favoritos(request):
    return render(request, 'favoritos.html')

def pagina_personagens(request):
    return render(request, 'personagens.html')

def pagina_criar_favorito(request):
    return render(request, 'criar_favorito.html')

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

@api_view(['POST'])
def criar_favorito(request):
    nome = request.data.get('nome')
    usuario_id = request.data.get('usuario_id')
    nota = request.data.get('nota')
    comentario = request.data.get('comentario')

    if not nome:
        return Response({"erro": "o campo nome_personagem é obrigatório"}, status=400)

    url = "https://hp-api.onrender.com/api/characters"
    response = requests.get(url)

    if response.status_code != 200:
        return Response({"erro": "erro ao consultar a API externa"}, status=500)

    personagens = response.json()

    personagem_encontrado = None

    for personagem in personagens:
        if personagem.get('name', '').lower() == nome.lower():
            personagem_encontrado = personagem
            break

    if not personagem_encontrado:
        return Response({"erro": "personagem não encontrado"}, status=404)
    
    favorito_existente = PersonagemFavorito.objects.filter(
    usuario_id=usuario_id,
    id_personagem_api=personagem_encontrado.get('id', '')
    ).first()

    if favorito_existente:
        return Response(
            {"erro": "esse personagem já foi favoritado por esse usuário"},
            status=400
        )

    favorito = PersonagemFavorito.objects.create(
        usuario_id=usuario_id,
        id_personagem_api=personagem_encontrado.get('id', ''),
        nome=personagem_encontrado.get('name', ''),
        casa=personagem_encontrado.get('house', ''),
        ator_personagem=personagem_encontrado.get('actor', ''),
        nota_pessoal=nota,
        comentario=comentario
    )

    serializer = PersonagemFavoritoSerializer(favorito)
    return Response(serializer.data, status=201)