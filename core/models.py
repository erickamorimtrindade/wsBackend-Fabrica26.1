from django.db import models


# Criacao dos modelos usados 
class Usuario(models.Model):
    nome = models.CharField(max_length=50)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.nome

class PersonagemFavorito(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='favoritos')
    id_personagem_api = models.CharField(max_length=100)
    nome_personagem = models.CharField(max_length=50)
    casa_personagem = models.CharField(max_length=30, blank=True, null=True)
    ator_personagem = models.CharField(max_length=50, blank=True, null=True)
    nota_pessoal = models.IntegerField()
    comentario = models.TextField(blank=True, null=True)
    data_salvo = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome_personagem