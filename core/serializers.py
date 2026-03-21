from rest_framework import serializers
from .models import Usuario, PersonagemFavorito

class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = '__all__'

class PersonagemFavoritoSerializer(serializers.ModelSerializer):
    class Meta:
        model = PersonagemFavorito
        fields = '__all__'
