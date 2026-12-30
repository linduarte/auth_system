
@"
# auth_system

Sistema simples de autenticação em linha de comando (CLI) construído em **Python**, **SQLite** e **Werkzeug**. Desenvolvido como laboratório prático para demonstrar armazenamento seguro de senhas, validação de login, controle de tentativas falhas e gerenciamento básico de sessões.

## Funcionalidades

- **Cadastro de usuários:** registro por e-mail e senha com validação de duplicidade (`UNIQUE`).
- **Armazenamento seguro de senhas:** geração de *hash* unidirecional com *salt* aleatório via `werkzeug.security`.
- **Login e verificação:** comparação segura de credenciais sem nunca armazenar senhas em texto puro.
- **Proteção contra força bruta:** contador de tentativas falhas (`failed_attempts`) com bloqueio após 5 erros consecutivos.
- **Gerenciamento de sessão:** geração de token aleatório (`secrets.token_hex`) para manter o usuário autenticado durante a execução.
- **Logout:** invalidação imediata do token de sessão ativo.

## Conceitos de Segurança Aplicados

### 1. Hashing em vez de senha em texto puro (e sem descriptografia)
A senha original nunca é inserida no banco de dados — armazenamos apenas o seu *hash*. Na autenticação, o sistema também **não descriptografa** o valor salvo. Em vez disso, a função `check_password_hash()` compara a senha enviada com o *hash* armazenado para confirmar se há correspondência. Isso garante que a aplicação valide credenciais sem precisar conhecer a senha original.

> **Dica importante:** não utilize `SHA-256` ou `MD5` puros para armazenar senhas. Prefira algoritmos dedicados de *password hashing*, como **scrypt** ou **Argon2id**, com parâmetros adequados e *salts* únicos — exatamente o tipo de proteção que os utilitários do Werkzeug oferecem sem exigir a escrita de lógica criptográfica própria.

### 2. Consultas parametrizadas contra SQL Injection
Os pontos de interrogação (`?`) usados nas instruções SQL funcionam como *placeholders* de parâmetros. Essa abordagem evita que entradas não confiáveis sejam concatenadas diretamente no comando SQL, prevenindo ataques de **SQL Injection**.

### 3. Mensagens de erro genéricas no login
Quando a autenticação falha, a resposta deve ser genérica — como *"E-mail ou senha inválidos"* — sem revelar se o e-mail existe ou não na base. Isso reduz a exposição de informações para quem tenta descobrir contas válidas por tentativa e erro.

### 4. Sessões para manter o usuário autenticado
Pedir e-mail e senha a cada nova página ou ação tornaria a experiência inviável. Uma **sessão** permite que a aplicação se lembre de que o usuário já foi autenticado com sucesso. Neste projeto, isso é simulado por meio de um token aleatório em memória (`active_sessions`), que é invalidado ao executar o logout.

## Estrutura do Projeto

```text
auth_system/
├── app.py          # Interface CLI e menu interativo
├── auth.py         # Lógica de cadastro, login, bloqueio e sessões
├── database.py     # Conexão e inicialização da tabela users no SQLite
├── users.db        # Banco de dados local (gerado automaticamente, fora do Git)
├── pyproject.toml  # Configuração e dependências gerenciadas pelo uv
└── .gitignore      # Ignora banco local, .venv e caches Python
Pré-requisitos
Python (gerenciado automaticamente pelo uv)

uv

Como Executar
1 - Sincronize as dependências do projeto:

```Powershell
uv sync
```
2 - Inicie a aplicação:

```Powershell
uv run app.py
```

## Fluxo de Uso
Escolha Registrar nova conta e informe um e-mail e uma senha (mínimo de 6 caracteres).

Escolha Entrar (Login) com as credenciais cadastradas.

Com a sessão ativa, acesse a Área restrita ou realize Logout para encerrar o token.

## Notas de Segurança (Ambiente de Estudo)
Este projeto tem foco didático em autenticação local. Em uma aplicação web ou de produção, os próximos passos recomendados seriam:

Persistir sessões com tempo de expiração em banco/Redis ou cookies HttpOnly + Secure.

Implementar desbloqueio automático temporizado após tentativas falhas.

Aplicar validação completa de formato de e-mail e políticas de senha mais fortes.
"@ | Set-Content -Path README.md -Encoding utf8

