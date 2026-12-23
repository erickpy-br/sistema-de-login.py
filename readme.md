# Sistema de Login em Python

Aplicação desktop de login e cadastro desenvolvida como projeto pessoal de estudos, utilizando **Python**, **CustomTkinter** e **SQLite**.

> **Status:** funcional. Cadastro, validações, autenticação e painel pós-login implementados e testados.

## Sobre o projeto

Este projeto foi criado para praticar lógica de programação, construção de interfaces gráficas, manipulação de imagens e persistência de dados em Python.

O fluxo completo funciona assim:

1. O usuário se cadastra com nome de usuário, e-mail e senha.
2. O sistema valida os campos e salva o usuário no banco SQLite.
3. No login, as credenciais são verificadas contra o banco.
4. Com login válido, o painel principal é exibido.

Projeto desenvolvido acompanhando a playlist [Sistema de Login Completo](https://youtube.com/playlist?list=PL6KTZQDPGs5j5kNB-Hpza1FzRpIG4CSCN), com melhorias próprias de organização e segurança.

## Funcionalidades

- Tela de login com mostrar/ocultar senha
- Tela de cadastro com nome de usuário, e-mail, senha e confirmação
- Validações: campos vazios, usuário e senha mínimos, e-mail válido e senhas iguais
- Bloqueio de nome de usuário e e-mail duplicados
- Banco de dados SQLite criado automaticamente
- Senhas protegidas com hash PBKDF2-HMAC-SHA256 e salt aleatório — nunca em texto puro
- Painel simples após o login, com opção de sair
- Testes automatizados da camada de banco de dados

## Tecnologias

- Python
- CustomTkinter
- Pillow
- SQLite (biblioteca padrão `sqlite3`)

## Como executar

Clone o repositório:

```bash
git clone https://github.com/erickpy-br/sistema-de-login.py.git
cd sistema-de-login.py
```

Crie e ative um ambiente virtual (opcional, mas recomendado):

```bash
python -m venv .venv
```

No Windows:

```bash
.venv\Scripts\activate
```

No Linux ou macOS:

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute a aplicação:

```bash
python main.py
```

Na primeira execução, o banco `sistema_cadastros.db` é criado automaticamente. Cadastre um usuário pela tela de cadastro e depois faça login.

## Testes

```bash
python -m unittest -v
```

Os testes cobrem cadastro, login válido, senha errada, usuário inexistente, campos vazios, e-mail inválido, senhas diferentes, duplicidade e garantia de que a senha não fica em texto puro no banco.

## Estrutura do projeto

```text
sistema-de-login.py/
├── main.py            # interface gráfica (CustomTkinter)
├── database.py        # banco de dados, validações e hash de senha
├── test_database.py   # testes automatizados
├── login-img.png      # imagem da tela de login
├── requirements.txt
└── readme.md
```

## Próximos passos

- [ ] Recuperação de senha
- [ ] Tela de perfil do usuário logado
- [ ] Empacotar como executável

## Autor

Desenvolvido por [Erick Almeida](https://github.com/erickpy-br), estudante de Engenharia de Software com foco em desenvolvimento back-end.
