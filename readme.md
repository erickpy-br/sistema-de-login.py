# Sistema de Login em Python

Aplicação desktop de login e cadastro desenvolvida como projeto pessoal de estudos, utilizando **Python** e **CustomTkinter**.

> **Status:** em desenvolvimento. A interface está funcional, mas a autenticação e o cadastro de usuários ainda não estão conectados a um banco de dados.

## Sobre o projeto

Este projeto foi criado para praticar lógica de programação, construção de interfaces gráficas e manipulação de imagens em Python.

A tela principal apresenta um formulário de login com campos de usuário e senha, opção para mostrar ou ocultar a senha e navegação para uma tela inicial de cadastro.

## Tecnologias

- Python
- CustomTkinter
- Pillow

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

## Estrutura do projeto

```text
sistema-de-login.py/
├── main.py
├── login-img.png
├── requirements.txt
└── readme.md
```

## Próximos passos

- [ ] Implementar autenticação com SQLite
- [ ] Salvar usuários cadastrados no banco de dados
- [ ] Validar campos vazios e credenciais incorretas
- [ ] Adicionar tela principal após o login
- [ ] Melhorar mensagens de erro e sucesso

## Autor

Desenvolvido por [Erick Almeida](https://github.com/erickpy-br), estudante de Engenharia de Software com foco em desenvolvimento back-end.
