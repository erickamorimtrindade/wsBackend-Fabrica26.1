# # 🧙‍♂️ Sistema de Favoritos Harry Potter

API desenvolvida com **Django** e **Django REST Framework** para gerenciamento de usuários e personagens favoritos do universo Harry Potter.

O projeto também conta com páginas HTML integradas consumindo a própria API, além de validações como bloqueio de favoritos duplicados.

---

## 🚀 Funcionalidades

* CRUD de usuários
* CRUD de personagens favoritos
* Integração com API externa de Harry Potter
* Criação de favoritos a partir do nome do personagem
* Bloqueio de favoritos duplicados por usuário
* Interface web simples utilizando Django Templates
* Edição e exclusão de favoritos via interface HTML

---

## 🧱 Tecnologias utilizadas

* Python
* Django
* Django REST Framework
* SQLite
* HTML + CSS
* JavaScript (Fetch API)
* Docker

---

## 📂 Estrutura do projeto

* `core/` → app principal com models, views e templates
* `templates/` → páginas HTML
* `static/` → arquivos CSS
* `Dockerfile` → configuração para containerização
* `requirements.txt` → dependências do projeto

---

## 🔗 Endpoints principais

### Usuários

* `GET /api/usuarios/`
* `POST /api/usuarios/`

### Favoritos

* `GET /api/favoritos/`
* `GET /api/favoritos/<id>/`
* `PATCH /api/favoritos/<id>/`
* `DELETE /api/favoritos/<id>/`

### Integração com API externa

* `GET /api/personagens/`

### Criar favorito via API externa

* `POST /api/criar-favorito/`

---

## 🌐 Páginas HTML

* `/` → página inicial
* `/usuarios/` → listagem de usuários
* `/favoritos/` → listagem de favoritos
* `/personagens/` → personagens da API externa
* `/criar-favorito/` → criação de favorito
* `/criar-usuario/` → criação de usuário
* `/editar-favorito/<id>/` → edição de favorito

---

## ⚙️ Como executar o projeto

### 1. Clonar o repositório

```bash
git clone <URL_DO_REPOSITORIO>
cd wsBackend-Fabrica26.1
```

---

### 2. Criar ambiente virtual

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

---

### 4. Rodar migrations

```bash
python manage.py migrate
```

---

### 5. Executar o servidor

```bash
python manage.py runserver
```

Acesse:

```
http://127.0.0.1:8000/
```

---

## 🐳 Docker

O projeto possui suporte a Docker.

### Build da imagem

```bash
docker build -t wsbackend .
```

### Rodar o container

```bash
docker run -p 8000:8000 wsbackend
```

---

## ⚠️ Observações

* O Docker pode exigir configuração adicional no Windows (WSL 2)
* O banco utilizado é SQLite (uso acadêmico)
* As páginas HTML consomem a API via JavaScript (fetch)

---

## 👨‍💻 Autor

Erick Amorim

---

## 📌 Considerações finais

Este projeto foi desenvolvido com foco em boas práticas de organização, consumo de API externa e uso de Django REST Framework, atendendo aos requisitos propostos.
