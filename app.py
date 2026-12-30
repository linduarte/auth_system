"""Módulo principal do sistema de autenticação."""

from auth import get_current_user, login_user, logout_user, register_user


def main():
    """Executar o menu principal do sistema de autenticação."""
    session_token = None

    while True:
        user = get_current_user(session_token)
        print("\n--- Sistema de Autenticação ---")
        if user:
            print(f"Sessão ativa: {user}")
            print("1. Acessar área restrita")
            print("2. Sair (Logout)")
        else:
            print("1. Registrar nova conta")
            print("2. Entrar (Login)")
        print("0. Encerrar programa")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "0":
            break
        elif not user:
            if opcao == "1":
                email = input("E-mail: ")
                senha = input("Senha (mín. 6 caracteres): ")
                _, msg = register_user(email, senha)
                print(msg)
            elif opcao == "2":
                email = input("E-mail: ")
                senha = input("Senha: ")
                token, msg = login_user(email, senha)
                print(msg)
                if token:
                    session_token = token
        else:
            if opcao == "1":
                print(f"\n[Área Restrita] Acesso autorizado para {user}.")
            elif opcao == "2":
                logout_user(session_token)
                session_token = None
                print("Logout realizado com sucesso.")


if __name__ == "__main__":
    main()
