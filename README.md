# Site Django

Sistema desenvolvido com **Django** para cadastro e gerenciamento de usuários através de um formulário simples contendo **Nome** e **CPF**.

## 📋 Funcionalidades

* Cadastro de usuários
* Validação de CPF
* Interface simples e responsiva
* Administração pelo Django Admin
* Banco de dados SQLite (padrão)
* Estrutura preparada para expansão

## 🛠️ Tecnologias utilizadas

* Python 3.x
* Django
* HTML5
* CSS3
* Bootstrap (opcional)

## 🚀 Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/shsergiosh/site_django.git
```

Entre na pasta do projeto:

```bash
cd site_django
```

### 2. Crie um ambiente virtual

Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows

```cmd
python -m venv venv
venv\Scripts\activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

Caso ainda não exista um arquivo `requirements.txt`, você pode gerá-lo com:

```bash
pip freeze > requirements.txt
```

### 4. Execute as migrações

```bash
python manage.py migrate
```

### 5. Crie um usuário administrador (opcional)

```bash
python manage.py createsuperuser
```

### 6. Inicie o servidor

```bash
python manage.py runserver
```

Acesse:

```
http://127.0.0.1:8000/
```

Painel administrativo:

```
http://127.0.0.1:8000/admin/
```

## 📂 Estrutura do projeto

```text
site_django/
│
├── manage.py
├── requirements.txt
├── db.sqlite3
├── app/
├── templates/
├── static/
└── README.md
```

## 📸 Telas

Você pode adicionar capturas de tela na pasta `docs/` e referenciá-las aqui.

Exemplo:

```markdown
![Página Inicial](docs/home.png)
```

## 🔧 Próximas melhorias

* Autenticação de usuários
* Busca por CPF
* Edição e exclusão de registros
* API REST com Django REST Framework
* Deploy em produção
* Testes automatizados

## 🤝 Contribuições

Contribuições são bem-vindas.

1. Faça um fork do projeto.
2. Crie uma branch para sua funcionalidade.
3. Faça seus commits.
4. Envie um Pull Request.

## 📄 Licença

Este projeto está licenciado sob a licença MIT.

## 👨‍💻 Autor

**Sérgio Henrique**

GitHub: https://github.com/shsergiosh
